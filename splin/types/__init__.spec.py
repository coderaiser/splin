from tapify import test

from splin import babel
from splin.types import isCall, isClassDef, isFunctionDef, isLambda, isName


def _call():
    found = []
    babel.traverse(babel.parse('f(a)\n'), {'Call': found.append})
    return found[0].node


@test('types: isName checks the fields')
def _(t):
    t.ok(isName(_call().func, value='f'))
    t.end()


@test('types: isCall checks the kind')
def _(t):
    t.ok(isCall(_call()))
    t.end()


@test('types: isLambda checks the kind')
def _(t):
    found = []
    babel.traverse(babel.parse('f(lambda: 1)\n'), {'Lambda': found.append})
    t.ok(isLambda(found[0].node))
    t.end()


@test('types: isFunctionDef checks the kind')
def _(t):
    found = []
    babel.traverse(babel.parse('def f():\n    pass\n'), {'FunctionDef': found.append})
    t.ok(isFunctionDef(found[0].node))
    t.end()


@test('types: isFunctionDef does not take another kind')
def _(t):
    t.not_ok(isFunctionDef(_call()))
    t.end()


@test('types: isClassDef checks the kind')
def _(t):
    found = []
    babel.traverse(babel.parse('class A:\n    pass\n'), {'ClassDef': found.append})
    t.ok(isClassDef(found[0].node))
    t.end()


@test('types: isClassDef does not take another kind')
def _(t):
    t.not_ok(isClassDef(_call()))
    t.end()
