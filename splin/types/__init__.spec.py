from tapify import test

from splin import babel
from splin.types import is_call, is_class_def, is_function_def, is_lambda, is_name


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


@test('types: is_function_def checks the kind')
def _(t):
    found = []
    babel.traverse(babel.parse('def f():\n    pass\n'), {'FunctionDef': found.append})
    t.ok(is_function_def(found[0].node))
    t.end()


@test('types: is_function_def does not take another kind')
def _(t):
    t.not_ok(is_function_def(_call()))
    t.end()


@test('types: is_class_def checks the kind')
def _(t):
    found = []
    babel.traverse(babel.parse('class A:\n    pass\n'), {'ClassDef': found.append})
    t.ok(is_class_def(found[0].node))
    t.end()


@test('types: is_class_def does not take another kind')
def _(t):
    t.not_ok(is_class_def(_call()))
    t.end()
