import io
import os
import tempfile
from pathlib import Path

from tapify import test

from splin import exit_codes
from splin.cli import main

SOURCE = "t.equal(expected, a)\n"
FIXED = "t.equal(a, expected)\n"


def _run(argv, files=None, env=None):
    out, err = io.StringIO(), io.StringIO()
    env = env or {}
    saved = {key: os.environ.get(key) for key in [*env, "CI", "SPLIN_FORMATTER"]}
    os.environ.pop("CI", None)
    os.environ.pop("SPLIN_FORMATTER", None)
    os.environ.update(env)
    with tempfile.TemporaryDirectory() as directory:
        previous = Path.cwd()
        os.chdir(directory)
        for name, text in (files or {}).items():
            Path(name).write_text(text)
        try:
            code = main(argv, out=out, err=err)
            content = {name: Path(name).read_text() for name in files or {}}
        finally:
            os.chdir(previous)
            for key, value in saved.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value
    return code, out.getvalue(), err.getvalue(), content


def _spec(argv, **kwargs):
    return _run([*argv, "a.spec.py"], {"a.spec.py": SOURCE}, **kwargs)


@test("cli: --help prints the usage")
def _(t):
    t.match(_run(["--help"])[1], "Usage: splin")
    t.end()


@test("cli: --version prints the version")
def _(t):
    t.match(_run(["-v"])[1], r"^v\d+\.\d+\.\d+")
    t.end()


@test("cli: an unknown flag gives INVALID_OPTION")
def _(t):
    t.equal(_run(["--unknown"])[0], exit_codes.INVALID_OPTION)
    t.end()


@test("cli: no path gives NO_FILES")
def _(t):
    t.equal(_run([])[0], exit_codes.NO_FILES)
    t.end()


@test("cli: a place gives PLACE")
def _(t):
    t.equal(_spec([])[0], exit_codes.PLACE)
    t.end()


@test("cli: the stream formatter prints the position")
def _(t):
    t.match(
        _spec(["-f", "stream"])[1], r"^a\.spec\.py:1:0: .* \(tapify/switch-expected-with-result\)"
    )
    t.end()


@test("cli: the default formatter is progress_bar")
def _(t):
    t.match(_spec([])[2], r"1/1 a\.spec\.py 1")
    t.end()


@test("cli: SPLIN_FORMATTER chooses the formatter")
def _(t):
    t.match(_spec([], env={"SPLIN_FORMATTER": "dump"})[1], r"✖ 1 errors in 1 files")
    t.end()


@test("cli: --format wins over SPLIN_FORMATTER")
def _(t):
    t.match(_spec(["-f", "stream"], env={"SPLIN_FORMATTER": "dump"})[1], r"^a\.spec\.py:1:0")
    t.end()


@test("cli: CI chooses the stream formatter")
def _(t):
    t.match(_spec([], env={"CI": "1"})[1], r"^a\.spec\.py:1:0")
    t.end()


@test("cli: --no-ci turns the CI rule off")
def _(t):
    t.match(_spec(["--no-ci"], env={"CI": "1"})[2], r"1/1")
    t.end()


@test("cli: an unknown formatter gives NO_FORMATTER")
def _(t):
    t.equal(_spec(["-f", "nope"])[0], exit_codes.NO_FORMATTER)
    t.end()


@test("cli: check mode does not change the file")
def _(t):
    t.equal(_spec([])[3]["a.spec.py"], SOURCE)
    t.end()


@test("cli: --fix changes the file")
def _(t):
    t.equal(_spec(["--fix"])[3]["a.spec.py"], FIXED)
    t.end()


@test("cli: --fix gives OK when nothing stays")
def _(t):
    t.equal(_spec(["--fix"])[0], exit_codes.OK)
    t.end()


@test("cli: a file that does not match the config has no place")
def _(t):
    t.equal(_run(["a.py"], {"a.py": SOURCE})[0], exit_codes.OK)
    t.end()


@test("cli: --no-config turns all rules on")
def _(t):
    t.equal(
        _run(["--no-config", "--plugins", "tapify", "a.py"], {"a.py": SOURCE})[0], exit_codes.PLACE
    )
    t.end()


@test("cli: --plugins does not repeat a plugin of the config")
def _(t):
    t.equal(_spec(["--plugins", "tapify", "-f", "stream"])[1].count("\n"), 1)
    t.end()


@test("cli: the config can turn a rule off")
def _(t):
    config = {".splin.toml": '[rules]\n"tapify/switch-expected-with-result" = "off"\n'}
    t.equal(_run(["a.spec.py"], {"a.spec.py": SOURCE, **config})[0], exit_codes.OK)
    t.end()


@test("cli: a bad config gives INVALID_CONFIG")
def _(t):
    t.equal(
        _run(["a.py"], {"a.py": SOURCE, ".splin.toml": "plugins = ["})[0], exit_codes.INVALID_CONFIG
    )
    t.end()


@test("cli: a missing plugin gives CANNOT_LOAD_PROCESSOR")
def _(t):
    t.equal(_spec(["--plugins", "nope"])[0], exit_codes.CANNOT_LOAD_PROCESSOR)
    t.end()


@test("cli: a syntax error gives UNHANDLED")
def _(t):
    t.equal(_run(["a.py"], {"a.py": "x = (\n"})[0], exit_codes.UNHANDLED)
    t.end()


@test("cli: a file with no change is not written")
def _(t):
    path = Path(tempfile.mkdtemp()) / "a.spec.py"
    path.write_text("x = 1\n")
    before = path.stat().st_mtime_ns
    main(["--fix", str(path)], out=io.StringIO(), err=io.StringIO())
    t.equal(path.stat().st_mtime_ns, before)
    t.end()


@test("cli: main reads sys.argv with no argument")
def _(t):
    import sys

    saved = sys.argv
    sys.argv = ["splin", "--version"]
    try:
        code = main(out=io.StringIO())
    finally:
        sys.argv = saved
    t.equal(code, 0)
    t.end()


@test("cli: a file that the config ignores is not linted")
def _(t):
    files = {"a.spec.py": SOURCE, ".splin.toml": 'ignore = ["a.*"]'}
    t.equal(_run(["a.spec.py"], files)[0], exit_codes.NO_FILES)
    t.end()
