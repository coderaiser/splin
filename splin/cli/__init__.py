import importlib
import os
import sys
from pathlib import Path

from splin import __version__, exit_codes
from splin.babel import ParseError
from splin.cli.get_files import get_files
from splin.cli.parse_args import InvalidOptionError, parse_args
from splin.cli.runner import Context, run_files
from splin.config import ConfigError, is_ignored, load
from splin.formatter import UnknownFormatterError, create_formatter

HELP = """Usage: splin [options] [path]

Options:
  -h, --help          print the help
  -v, --version       print the version
  -f, --format NAME   stream | dump | progress_bar (default: progress_bar)
      --fix           apply the fixes
      --fix-count N   count of fix rounds (default: 4)
      --plugins LIST  more plugins, comma-separated
      --no-config     do not read the config
      --no-ci         turn off the CI detection

Environment:
  SPLIN_FORMATTER     the name of the formatter
  SPLIN_PROGRESS_BAR  0 turns the bar off
"""


def _early_exit(args, out):
    if args.help:
        out.write(HELP)
        return exit_codes.OK
    if args.version:
        out.write(f"v{__version__}\n")
        return exit_codes.OK
    return None


def _formatter_name(args):
    if args.format:
        return args.format
    if os.environ.get("SPLIN_FORMATTER"):
        return os.environ["SPLIN_FORMATTER"]
    if os.environ.get("CI") and not args.no_ci:
        return "stream"
    return "progress_bar"


def _plugin_names(args, config):
    names = [] if config is None else list(config["plugins"])
    return names + [name for name in args.plugins if name not in names]


def _run(args, files, out, err):
    try:
        config = None if args.no_config else load(Path.cwd())
    except ConfigError as error:
        err.write(f"{error}\n")
        return exit_codes.INVALID_CONFIG
    if config is not None:
        files = [path for path in files if not is_ignored(config, path)]
    if not files:
        return exit_codes.NO_FILES
    try:
        formatter = create_formatter(_formatter_name(args), stream=err)
    except UnknownFormatterError as error:
        err.write(f"Unknown formatter: {error}\n")
        return exit_codes.NO_FORMATTER
    try:
        plugins = [
            importlib.import_module(f"splin.plugins.{name}") for name in _plugin_names(args, config)
        ]
    except ImportError as error:
        err.write(f"{error}\n")
        return exit_codes.CANNOT_LOAD_PROCESSOR
    context = Context(args.fix, args.fix_count, plugins, config, formatter, out)
    try:
        count = run_files([Path(path) for path in files], context)
    except ParseError as error:
        err.write(f"{error}\n")
        return exit_codes.UNHANDLED
    return exit_codes.PLACE if count else exit_codes.OK


def main(argv=None, out=None, err=None):
    out = out or sys.stdout
    err = err or sys.stderr
    try:
        args = parse_args(sys.argv[1:] if argv is None else argv)
    except InvalidOptionError as error:
        err.write(f"{error}\n")
        return exit_codes.INVALID_OPTION
    early = _early_exit(args, out)
    if early is not None:
        return early
    files = get_files(args.paths)
    if not files:
        return exit_codes.NO_FILES
    return _run(args, files, out, err)
