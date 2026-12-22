import contextlib
import io
import runpy
import sys

from tapify import test

from splin import __version__


def _run_main():
    saved = sys.argv
    sys.argv = ['splin', '--version']
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            runpy.run_module('splin', run_name='__main__')
    except SystemExit as error:
        return error.code, out.getvalue()
    finally:
        sys.argv = saved
    return None, out.getvalue()


@test('__main__: runs the CLI and exits')
def _(t):
    result = _run_main()[0]
    t.equal(result, 0)
    t.end()


@test('__main__: prints the version to stdout')
def _(t):
    result = _run_main()[1]
    t.equal(result, f'v{__version__}\n')
    t.end()
