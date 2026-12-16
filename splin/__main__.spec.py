import runpy
import sys

from tapify import test


@test("__main__: runs the CLI and exits")
def _(t):
    saved = sys.argv
    sys.argv = ["splin", "--version"]
    try:
        runpy.run_module("splin", run_name="__main__")
    except SystemExit as error:
        code = error.code
    finally:
        sys.argv = saved
    t.equal(code, 0)
    t.end()
