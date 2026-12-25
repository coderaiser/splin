import os
import shutil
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
from splin.cli.ruff import has_ruff_config
from splin.cli.ruler import RulerError, is_ruler, match_rules, toggle
from splin.cli.runner import Context, run_files
from splin.config import ConfigError
from splin.formatter import UnknownFormatterError, create_formatter, style

HELP = """Usage: splin [options] [path]
Options: 
   -h, --help                  display this help and exit
   -v, --version               output version information and exit
   -f, --format [formatter]    use a specific output format, the default is: 'progress-bar' \
locally and 'stream' on CI
   -s, --staged                add staged files when in git repository
   -i, --interactive           set lint options using interactive menu
   --fix                       apply fixes of errors to code
   --fix-count [count = 10]    count of fixes rounds
   --rulesdir                  use additional rules from directory
   --transform [replacer]      apply Replacer, for example 'foo(__a) -> bar(__a)', \
read about Replacer https://git.io/JqcMn
   --plugins [plugins]         a comma-separated list of plugins to use
   --enable [rule]             enable the rule and save it to '.splin.toml' \
walking up parent directories
   --disable [rule]            disable the rule and save it to '.splin.toml' \
walking up parent directories
   --enable-all                enable all found rules and save them to '.splin.toml' \
walking up parent directories
   --disable-all               disable all found rules (set baseline) \
and save them to '.splin.toml' walking up parent directories
   --match [pattern]           read '.splin.toml' and convert 'rules' to 'match' \
according to 'pattern'
   --fresh                     generate a fresh cache
   --no-config                 avoid reading '.splin.toml'
   --no-ci                     disable the CI detection
   --no-cache                  disable the cache
   --no-worker                 disable worker thread
"""


def write_error(err, message, *, raw):
    colored = getattr(err, 'isatty', lambda: False)() and 'NO_COLOR' not in os.environ
    err.write(f'{message}\n' if raw else style(f'🐊 {message}', 'red', enabled=colored) + '\n')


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
        write_error(self.err, message, raw=self.args.raw)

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
    if not (changed and has_ruff_config(Path.cwd()) and shutil.which('ruff')):
        return None
    try:
        command = ['ruff', 'format', '--force-exclude', *map(str, changed)]
        subprocess.run(command, check=True, capture_output=True)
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
    argv = sys.argv[1:] if argv is None else argv
    try:
        args = parse_args(argv)
    except InvalidOptionError as error:
        write_error(err, str(error), raw='--raw' in argv)
        return exit_codes.INVALID_OPTION
    session = Session(args, out or sys.stdout, err, create)
    for step in STEPS:
        code = step(session)
        if code is not None:
            return code
    return _exit(session)
