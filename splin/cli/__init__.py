import importlib
import sys
from pathlib import Path

from splin import __version__, exit_codes, splin
from splin.babel import ParseError
from splin.cli.get_files import get_files
from splin.cli.parse_args import InvalidOptionError, parse_args

HELP = """Usage: splin [options] [path]

Options:
  -h, --help          print the help
  -v, --version       print the version
      --fix           apply the fixes
      --fix-count N   count of fix rounds (default: 4)
      --plugins LIST  comma-separated plugins (default: tapify)
"""


def _lint(path, args, plugins, out):
    source = path.read_text()
    code, places = splin(source, fix=args.fix, plugins=plugins, fix_count=args.fix_count)
    if code != source:
        path.write_text(code)
    for place in places:
        position = place.position
        out.write(f"{path}:{position.line}:{position.column}: {place.message} ({place.rule})\n")
    return len(places)


def _early_exit(args, out):
    if args.help:
        out.write(HELP)
        return exit_codes.OK
    if args.version:
        out.write(f"v{__version__}\n")
        return exit_codes.OK
    return None


def _run(args, files, out, err):
    try:
        plugins = [importlib.import_module(f"splin.plugins.{name}") for name in args.plugins]
    except ImportError as error:
        err.write(f"{error}\n")
        return exit_codes.CANNOT_LOAD_PROCESSOR
    try:
        count = sum(_lint(Path(path), args, plugins, out) for path in files)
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
