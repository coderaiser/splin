import argparse

DEFAULT_FIX_COUNT = 10
DEFAULT_PLUGINS = ''


class InvalidOptionError(Exception):
    pass


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise InvalidOptionError(message)


def parse_args(argv):
    parser = _Parser(prog='splin', add_help=False)
    parser.add_argument('-h', '--help', action='store_true')
    parser.add_argument('-v', '--version', action='store_true')
    parser.add_argument('-f', '--format')
    parser.add_argument('-s', '--staged', action='store_true')
    parser.add_argument('-t', '--transform')
    parser.add_argument('--rulesdir')
    parser.add_argument('--fresh', action='store_true')
    parser.add_argument('--no-cache', action='store_true')
    parser.add_argument('--no-worker', action='store_true')
    parser.add_argument('--raw', action='store_true')
    parser.add_argument('--fix', action='store_true')
    parser.add_argument('--fix-count', type=int, default=DEFAULT_FIX_COUNT)
    parser.add_argument('--no-config', action='store_true')
    parser.add_argument('--no-ci', action='store_true')
    parser.add_argument('--plugins', default=DEFAULT_PLUGINS)
    parser.add_argument('--enable')
    parser.add_argument('--disable')
    parser.add_argument('--enable-all', action='store_true')
    parser.add_argument('--disable-all', action='store_true')
    parser.add_argument('--match')
    parser.add_argument('-i', '--interactive', action='store_true')
    parser.add_argument('--ruff-format', action='store_true')
    parser.add_argument('paths', nargs='*')
    args = parser.parse_intermixed_args(argv)
    args.plugins = [name for name in args.plugins.split(',') if name]
    return args
