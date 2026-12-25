from tapify import test

from splin.cli.parse_args import InvalidOptionError, parse_args


@test('parse_args: --fix is off by default')
def _(t):
    t.not_ok(parse_args([]).fix)
    t.end()


@test('parse_args: --fix turns the fix on')
def _(t):
    t.ok(parse_args(['--fix']).fix)
    t.end()


@test('parse_args: --fix-count is 10 by default')
def _(t):
    result = parse_args([]).fix_count
    t.equal(result, 10)
    t.end()


@test('parse_args: --fix-count takes a number')
def _(t):
    result = parse_args(['--fix-count', '2']).fix_count
    t.equal(result, 2)
    t.end()


@test('parse_args: --plugins is a list')
def _(t):
    expected = ['a', 'b']
    result = parse_args(['--plugins', 'a,b']).plugins
    t.deep_equal(result, expected)
    t.end()


@test('parse_args: --plugins is empty by default')
def _(t):
    expected = []
    result = parse_args([]).plugins
    t.deep_equal(result, expected)
    t.end()


@test('parse_args: -h and -v are flags')
def _(t):
    args = parse_args(['-h', '-v'])
    expected = (True, True)
    t.deep_equal((args.help, args.version), expected)
    t.end()


@test('parse_args: the paths are the rest')
def _(t):
    expected = ['a.py', 'b.py']
    result = parse_args(['a.py', '--fix', 'b.py']).paths
    t.deep_equal(result, expected)
    t.end()


@test('parse_args: an unknown flag is an error')
def _(t):
    try:
        parse_args(['--unknown'])
    except InvalidOptionError:
        t.pass_('raised')
    else:
        t.fail('no error')
    t.end()


@test('parse_args: -f takes a formatter name')
def _(t):
    result = parse_args(['-f', 'dump']).format
    expected = 'dump'
    t.equal(result, expected)
    t.end()


@test('parse_args: --no-config and --no-ci are flags')
def _(t):
    args = parse_args(['--no-config', '--no-ci'])
    expected = (True, True)
    t.deep_equal((args.no_config, args.no_ci), expected)
    t.end()


def _error(argv):
    try:
        parse_args(argv)
    except InvalidOptionError as error:
        return str(error)


@test('parse_args: an unknown flag suggests the closest one')
def _(t):
    result = _error(['--nope'])
    expected = 'Invalid option `--nope`. Perhaps you meant `--ci`'
    t.equal(result, expected)
    t.end()


@test('parse_args: an unknown short flag has no suggestion')
def _(t):
    result = _error(['-z'])
    expected = "Invalid option '-z'"
    t.equal(result, expected)
    t.end()


@test('parse_args: a flag with a bad value is an invalid option')
def _(t):
    t.match(_error(['--fix-count', 'x']), 'invalid int value')
    t.end()
