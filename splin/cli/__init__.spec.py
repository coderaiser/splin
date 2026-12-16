import io
import os
import tempfile
from pathlib import Path

from tapify import test

from splin import exit_codes
from splin.cli import main

SOURCE = "t.equal(expected, a)\n"


def _run(argv, files=None):
    out, err = io.StringIO(), io.StringIO()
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
    return code, out.getvalue(), err.getvalue(), content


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
    t.equal(_run(["a.py"], {"a.py": SOURCE})[0], exit_codes.PLACE)
    t.end()


@test("cli: a place is printed with its position")
def _(t):
    t.match(
        _run(["a.py"], {"a.py": SOURCE})[1],
        r"^a\.py:1:0: .* \(tapify/switch-expected-with-result\)",
    )
    t.end()


@test("cli: check mode does not change the file")
def _(t):
    t.equal(_run(["a.py"], {"a.py": SOURCE})[3]["a.py"], SOURCE)
    t.end()


@test("cli: --fix changes the file")
def _(t):
    t.equal(_run(["--fix", "a.py"], {"a.py": SOURCE})[3]["a.py"], "t.equal(a, expected)\n")
    t.end()


@test("cli: --fix gives OK when nothing stays")
def _(t):
    t.equal(_run(["--fix", "a.py"], {"a.py": SOURCE})[0], exit_codes.OK)
    t.end()


@test("cli: a clean file gives OK")
def _(t):
    t.equal(_run(["a.py"], {"a.py": "x = 1\n"})[0], exit_codes.OK)
    t.end()


@test("cli: a missing plugin gives CANNOT_LOAD_PROCESSOR")
def _(t):
    t.equal(
        _run(["--plugins", "nope", "a.py"], {"a.py": SOURCE})[0], exit_codes.CANNOT_LOAD_PROCESSOR
    )
    t.end()


@test("cli: a syntax error gives UNHANDLED")
def _(t):
    t.equal(_run(["a.py"], {"a.py": "x = (\n"})[0], exit_codes.UNHANDLED)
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
