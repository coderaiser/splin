import argparse

DEFAULT_FIX_COUNT = 10
DEFAULT_PLUGINS = ''
OPTIONS = (
    'ci',
    'cache',
    'version',
    'help',
    'fix',
    'fresh',
    'raw',
    'worker',
    'enable-all',
    'disable-all',
    'config',
    'staged',
    'interactive',
    'format',
    'disable',
    'enable',
    'rulesdir',
    'transform',
    'plugins',
    'match',
    'fix-count',
)


class InvalidOptionError(Exception):
    pass


def _distance(a, b):
    row = list(range(len(b) + 1))
    for i, left in enumerate(a, 1):
        previous, row[0] = row[0], i
        for j, right in enumerate(b, 1):
            previous, row[j] = (
                row[j],
                min(row[j] + 1, row[j - 1] + 1, previous + (left != right)),
            )
    return row[-1]


def _invalid(argument):
    name = argument.lstrip('-').split('=')[0]
    if len(name) == 1:
        return f"Invalid option '-{name}'"
    closest = min(OPTIONS, key=lambda option: _distance(name, option))
    return f'Invalid option `--{name}`. Perhaps you meant `--{closest}`'


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise InvalidOptionError(message)


def parse_args(argv):
    parser = _Parser(prog='splin', add_help=False, allow_abbrev=False)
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
    for name in ('--ci', '--cache', '--worker', '--config'):
        parser.add_argument(name, action='store_true')
    parser.add_argument('paths', nargs='*')
    args, unknown = parser.parse_known_intermixed_args(argv)
    if unknown:
        raise InvalidOptionError(_invalid(unknown[0]))
    args.plugins = [name for name in args.plugins.split(',') if name]
    return args
