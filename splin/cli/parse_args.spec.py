from tapify import test

from splin.cli.parse_args import InvalidOptionError, parse_args


@test("parse_args: --fix is off by default")
def _(t):
    t.not_ok(parse_args([]).fix)
    t.end()


@test("parse_args: --fix turns the fix on")
def _(t):
    t.ok(parse_args(["--fix"]).fix)
    t.end()


@test("parse_args: --fix-count is 4 by default")
def _(t):
    t.equal(parse_args([]).fix_count, 4)
    t.end()


@test("parse_args: --fix-count takes a number")
def _(t):
    t.equal(parse_args(["--fix-count", "2"]).fix_count, 2)
    t.end()


@test("parse_args: --plugins is a list")
def _(t):
    expected = ["a", "b"]
    t.deep_equal(parse_args(["--plugins", "a,b"]).plugins, expected)
    t.end()


@test("parse_args: --plugins is empty by default")
def _(t):
    expected = []
    t.deep_equal(parse_args([]).plugins, expected)
    t.end()


@test("parse_args: -h and -v are flags")
def _(t):
    args = parse_args(["-h", "-v"])
    expected = (True, True)
    t.deep_equal((args.help, args.version), expected)
    t.end()


@test("parse_args: the paths are the rest")
def _(t):
    expected = ["a.py", "b.py"]
    t.deep_equal(parse_args(["a.py", "--fix", "b.py"]).paths, expected)
    t.end()


@test("parse_args: an unknown flag is an error")
def _(t):
    try:
        parse_args(["--unknown"])
    except InvalidOptionError:
        t.pass_("raised")
    else:
        t.fail("no error")
    t.end()


@test("parse_args: -f takes a formatter name")
def _(t):
    t.equal(parse_args(["-f", "dump"]).format, "dump")
    t.end()


@test("parse_args: --no-config and --no-ci are flags")
def _(t):
    args = parse_args(["--no-config", "--no-ci"])
    expected = (True, True)
    t.deep_equal((args.no_config, args.no_ci), expected)
    t.end()
