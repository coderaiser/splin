from tapify import test

from splin import babel
from splin.types import is_call, is_name


def _call():
    found = []
    babel.traverse(babel.parse("f(a)\n"), {"Call": found.append})
    return found[0].node


@test("types: is_name checks the fields")
def _(t):
    t.ok(is_name(_call().func, value="f"))
    t.end()


@test("types: is_call checks the kind")
def _(t):
    t.ok(is_call(_call()))
    t.end()
