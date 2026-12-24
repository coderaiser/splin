import os
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from splin import __version__, exit_codes
from splin.cli.cache import FileCache, options_key
from splin.cli.extra_rules import InvalidTransformError, rules_dir_plugin, transform_plugin
from splin.cli.get_files import NoFilesError, get_files
from splin.cli.git import stage, staged_files
from splin.cli.parse_args import InvalidOptionError, parse_args
from splin.cli.plugins import load_plugin
from splin.cli.project import Project
from splin.cli.ruler import RulerError, is_ruler, match_rules, toggle
from splin.cli.runner import Context, run_files
from splin.config import ConfigError
from splin.formatter import UnknownFormatterError, create_formatter

HELP = """Usage: splin [options] [path]

Options:
  -h, --help          print the help
  -v, --version       print the version
  -f, --format NAME   stream | dump | progress_bar | json | json_lines | progress
                      | codeframe | frame | memory | time (default: progress_bar)
  -s, --staged        add the staged files
      --enable RULE   turn a rule on in the config
      --disable RULE  turn a rule off in the config
      --enable-all    turn on the rules that are off or report
      --disable-all   turn off the rules that report
      --match GLOB    move the rules of the config to match
  -i, --interactive   choose the formatter
      --ruff-format   run 'ruff format' on the fixed files
  -t, --transform T   apply one Replacer: "from -> to"
      --rulesdir DIR  use more rules from a directory
      --fix           apply the fixes
      --fix-count N   count of fix rounds (default: 10)
      --plugins LIST  more plugins, comma-separated
      --fresh         write a fresh cache
      --no-cache      turn off the cache
      --no-worker     lint in the main process
      --no-config     do not read the config
      --no-ci         turn off the CI detection
      --raw           print the errors without decoration

Environment:
  SPLIN_FORMATTER     the name of the formatter
  SPLIN_FILES         more paths, comma-separated
  SPLIN_TIME          print the time of the run and of each rule
  DEBUG               splin:runner prints the time of each rule for each file
  SPLIN_PROGRESS_BAR  0 turns the bar off
  SPLIN_FORMATTER_MEMORY_HEAP
                      1 adds the heap to the memory formatter (slow)
"""


@dataclass
class Session:
    args: Any
    out: Any
    err: Any
    create: Any = create_formatter
    project: Any = None
    formatter: Any = None
    files: list = field(default_factory=list)
    plugins: list = field(default_factory=list)
    context: Any = None

    def fail(self, message):
        self.err.write(f'{message}\n' if self.args.raw else f'splin: {message}\n')

    @property
    def is_timed(self):
        return os.environ.get('SPLIN_TIME', '0') != '0'

    @property
    def is_debug(self):
        return 'splin:runner' in os.environ.get('DEBUG', '')

    @property
    def is_colored(self):
        is_tty = getattr(self.out, 'isatty', lambda: False)()
        return is_tty and 'NO_COLOR' not in os.environ

    @property
    def is_ci(self):
        return bool(os.environ.get('CI')) and not self.args.no_ci


def _version(session):
    if session.args.version:
        session.out.write(f'v{__version__}\n')
        return exit_codes.OK
    return None


def _help(session):
    if session.args.help:
        session.out.write(HELP)
        return exit_codes.OK
    return None


def _config(session):
    if session.args.no_config:
        return None
    try:
        session.project = Project()
        session.project.config_of(Path.cwd())
    except ConfigError as error:
        session.fail(str(error))
        return exit_codes.INVALID_CONFIG
    return None


def _formatter_name(session):
    args = session.args
    if args.format:
        return args.format
    if os.environ.get('SPLIN_FORMATTER'):
        return os.environ['SPLIN_FORMATTER']
    return 'stream' if session.is_ci else 'progress_bar'


def _ruler(session):
    args = session.args
    if args.fix and is_ruler(args):
        session.fail("'--fix' cannot be used with ruler toggler ('--enable', '--disable')")
        return exit_codes.RULER_WITH_FIX
    if (args.enable_all or args.disable_all) and not _paths(args):
        session.fail("'path' is missing for ruler toggler ('--enable-all', '--disable-all')")
        return exit_codes.RULER_NO_FILES
    try:
        if args.match:
            match_rules(args.match)
            return exit_codes.OK
        if args.enable or args.disable:
            toggle(enable=args.enable, disable=args.disable)
            return exit_codes.OK
    except RulerError as error:
        session.fail(str(error))
        return exit_codes.INVALID_CONFIG
    return None


def _interactive(session):
    if not session.args.interactive:
        return None
    for index, name in enumerate(FORMATTERS, 1):
        session.err.write(f'{index:>2}) {name}\n')
    session.err.write('formatter: ')
    session.err.flush()
    answer = sys.stdin.readline().strip()
    if answer.isdigit() and 0 < int(answer) <= len(FORMATTERS):
        answer = FORMATTERS[int(answer) - 1]
    if answer not in FORMATTERS:
        return exit_codes.INTERACTIVE_CANCELED
    session.args.format = answer
    return None


def _formatter(session):
    try:
        session.formatter = session.create(
            _formatter_name(session), stream=session.err, colors=session.is_colored
        )
    except UnknownFormatterError as error:
        session.fail(f'Unknown formatter: {error}')
        return exit_codes.NO_FORMATTER
    return None


def _paths(args):
    extra = [path for path in os.environ.get('SPLIN_FILES', '').split(',') if path]
    return [*args.paths, *extra]


def _collect(session):
    files = get_files(_paths(session.args))
    if session.args.staged:
        files += [path for path in staged_files() if path not in files]
    return files


def _files(session):
    try:
        files = _collect(session)
    except NoFilesError as error:
        session.fail(f"No files matching the pattern '{error}' were found")
        return exit_codes.NO_FILES
    except (subprocess.CalledProcessError, OSError) as error:
        session.fail(str(error))
        return exit_codes.CANNOT_LINT_STAGED
    if session.project is not None:
        try:
            files = [path for path in files if not session.project.is_ignored(path)]
        except ConfigError as error:
            session.fail(str(error))
            return exit_codes.INVALID_CONFIG
    session.files = files
    if files:
        return None
    return exit_codes.OK


def _plugin_names(session):
    project = session.project
    names = [] if project is None else project.plugin_names(session.files)
    return names + [name for name in session.args.plugins if name not in names]


def _plugins(session):
    args = session.args
    extra = []
    try:
        modules = {name: load_plugin(name) for name in _plugin_names(session)}
        if args.rulesdir:
            extra.append(rules_dir_plugin(args.rulesdir))
        if args.transform:
            extra.append(transform_plugin(args.transform))
    except InvalidTransformError as error:
        session.fail(f'Invalid transform: {error}')
        return exit_codes.INVALID_OPTION
    except ImportError as error:
        session.fail(str(error))
        return exit_codes.CANNOT_LOAD_PROCESSOR
    session.plugins = [*modules.values(), *extra]
    if session.project is not None:
        session.project.use(modules, [*args.plugins], extra)
    return None


def _cache(session):
    args = session.args
    enabled = not (
        args.no_cache
        or session.is_ci
        or session.is_timed
        or session.is_debug
        or args.rulesdir
        or args.transform
    )
    plugins = [(plugin.name, sorted(plugin.rules)) for plugin in session.plugins]
    configs = None if session.project is None else session.project.configs
    key = options_key(__version__, plugins, configs)
    return FileCache(Path.cwd(), key, enabled=enabled, fresh=args.fresh)


def _run(session):
    args = session.args
    cache = _cache(session)
    session.context = Context(
        args.fix,
        args.fix_count,
        session.plugins,
        None if session.project is None else session.project.lint_config,
        session.formatter,
        session.out,
        cache,
        times={} if session.is_timed or session.is_debug else None,
        log=(lambda text: session.err.write(f'{text}\n')) if session.is_debug else None,
    )
    started = time.perf_counter()
    try:
        run_files([Path(path) for path in session.files], session.context)
    except KeyboardInterrupt:
        text = getattr(session.formatter, 'stop', lambda: None)()
        if text:
            session.out.write(text)
        return exit_codes.WAS_STOP
    cache.save()
    if session.is_timed:
        times = session.context.times
        for name in sorted(times, key=times.get, reverse=True):
            session.err.write(f'{name}: {times[name]:.3f}s\n')
        session.err.write(f'time: {time.perf_counter() - started:.3f}s\n')
    return None


def _toggle_all(session):
    args = session.args
    if not (args.enable_all or args.disable_all):
        return None
    try:
        toggle(places=session.context.rules, enable_all=args.enable_all)
    except RulerError as error:
        session.fail(str(error))
        return exit_codes.INVALID_CONFIG
    return exit_codes.OK


def _ruff(session):
    changed = session.context.changed
    if not (session.args.ruff_format and changed):
        return None
    try:
        subprocess.run(['ruff', 'format', *map(str, changed)], check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError) as error:
        session.fail(str(error))
        return exit_codes.UNHANDLED
    return None


def _stage(session):
    context = session.context
    if not (session.args.fix and session.args.staged and context.changed):
        return None
    try:
        stage(context.changed)
    except (subprocess.CalledProcessError, OSError) as error:
        session.fail(str(error))
        return exit_codes.STAGE
    return None


def _exit(session):
    return exit_codes.PLACE if session.context.errors_count else exit_codes.OK


STEPS = (
    _version,
    _help,
    _config,
    _ruler,
    _interactive,
    _formatter,
    _files,
    _plugins,
    _run,
    _toggle_all,
    _ruff,
    _stage,
)

FORMATTERS = (
    'progress_bar',
    'stream',
    'dump',
    'json',
    'json_lines',
    'progress',
    'codeframe',
    'frame',
    'memory',
    'time',
)


def main(argv=None, out=None, err=None, create=create_formatter):
    err = err or sys.stderr
    try:
        args = parse_args(sys.argv[1:] if argv is None else argv)
    except InvalidOptionError as error:
        err.write(f'{error}\n')
        return exit_codes.INVALID_OPTION
    session = Session(args, out or sys.stdout, err, create)
    for step in STEPS:
        code = step(session)
        if code is not None:
            return code
    return _exit(session)
