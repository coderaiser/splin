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
    t.deep_equal(parse_args(["--plugins", "a,b"]).plugins, ["a", "b"])
    t.end()


@test("parse_args: --plugins is empty by default")
def _(t):
    t.deep_equal(parse_args([]).plugins, [])
    t.end()


@test("parse_args: -h and -v are flags")
def _(t):
    args = parse_args(["-h", "-v"])
    t.deep_equal((args.help, args.version), (True, True))
    t.end()


@test("parse_args: the paths are the rest")
def _(t):
    t.deep_equal(parse_args(["a.py", "--fix", "b.py"]).paths, ["a.py", "b.py"])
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
    t.deep_equal((args.no_config, args.no_ci), (True, True))
    t.end()
