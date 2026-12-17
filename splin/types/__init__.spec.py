from tapify import test

from splin import babel
from splin.types import is_call, is_lambda, is_name, is_without_params


def _call():
    found = []
    babel.traverse(babel.parse('f(a)\n'), {'Call': found.append})
    return found[0].node


@test('types: is_name checks the fields')
def _(t):
    t.ok(is_name(_call().func, value='f'))
    t.end()


@test('types: is_call checks the kind')
def _(t):
    t.ok(is_call(_call()))
    t.end()


@test('types: is_lambda checks the kind')
def _(t):
    found = []
    babel.traverse(babel.parse('f(lambda: 1)\n'), {'Lambda': found.append})
    t.ok(is_lambda(found[0].node))
    t.end()


@test('types: is_without_params checks that a function has no parameters')
def _(t):
    found = []
    babel.traverse(babel.parse('f(lambda: 1, lambda a: 1)\n'), {'Lambda': found.append})
    result = [is_without_params(path.node) for path in found]
    expected = [True, False]
    t.deep_equal(result, expected)
    t.end()
