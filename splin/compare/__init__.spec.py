from tapify import test

from splin import babel, compare


def _call(source):
    found = []
    babel.traverse(babel.parse(source), {'Call': found.append})
    return found[0].node


def _values(source, template):
    return compare.get_template_values(_call(source), template)


@test('compare: get_template_values gives the variables of a template')
def _(t):
    result = sorted(_values('f(1)\n', 'f(__a)'))
    expected = ['__a']
    t.deep_equal(result, expected)
    t.end()


@test('compare: get_template_values gives None for another node')
def _(t):
    t.not_ok(_values('f(1)\n', 'g(__a)'))
    t.end()


@test('compare: get_template_values gives None for another kind of node')
def _(t):
    t.not_ok(_values('f(1)\n', 'f(__a.b)'))
    t.end()


@test('compare: get_template_values gives None for a plain value in place of a node')
def _(t):
    t.not_ok(_values('f(1)\n', 'f(x=__a)'))
    t.end()


@test('compare: get_template_values gives None when a value differs')
def _(t):
    t.not_ok(_values('f(1)\n', 'f(2)'))
    t.end()


@test('compare: get_template_values gives None when the template has more arguments')
def _(t):
    t.not_ok(_values('f(1)\n', 'f(__a, __b)'))
    t.end()


@test('compare: get_template_values gives None when the node has more arguments')
def _(t):
    t.not_ok(_values('f(1, 2)\n', 'f(__a)'))
    t.end()


@test('compare: get_template_values uses a placeholder inside an expression')
def _(t):
    result = sorted(_values('f(a.b)\n', 'f(__a.b)'))
    expected = ['__a']
    t.deep_equal(result, expected)
    t.end()


@test('compare: get_template_values keeps the keyword of an argument')
def _(t):
    result = sorted(_values('f(x=a)\n', 'f(x=__a)'))
    expected = ['__a']
    t.deep_equal(result, expected)
    t.end()


@test('compare: get_template_values ignores the spaces of the source')
def _(t):
    t.ok(_values('f( a,b )\n', 'f(a, b)') is not None)
    t.end()


@test('compare: get_template_values gives the argument for a placeholder')
def _(t):
    t.equal(_values('f(1)\n', 'f(__a)')['__a'].value.value, '1')
    t.end()


@test('compare: get_template_values gives the name for a placeholder in an expression')
def _(t):
    t.equal(_values('t.equal(1)\n', 't.__a(1)')['__a'].value, 'equal')
    t.end()


@test('compare: get_template_values uses __args for any arguments')
def _(t):
    result = _values('t.equal(1, 2, 3)\n', 't.__a(__args)').keys()
    t.deep_equal(result, {'__a': 1, '__args': 1}.keys())
    t.end()


@test('compare: get_template_values gives the arguments for __args')
def _(t):
    result = len(_values('f(1, 2, 3)\n', 'f(__args)')['__args'])
    t.equal(result, 3)
    t.end()


@test('compare: get_template_values gives the arguments before the end for __args')
def _(t):
    result = len(_values('f(1, 2, 3)\n', 'f(__args, __a)')['__args'])
    t.equal(result, 2)
    t.end()


@test('compare: get_template_values uses __args with no arguments')
def _(t):
    t.ok(_values('f()\n', 'f(__args)') is not None)
    t.end()


@test('compare: get_template_values finds the end after __args')
def _(t):
    t.equal(_values('f(1, 2, 3)\n', 'f(__args, __a)')['__a'].value.value, '3')
    t.end()


@test('compare: get_template_values gives None when nothing is left after __args')
def _(t):
    t.not_ok(_values('f(1, 2)\n', 'f(__args, x)'))
    t.end()


@test('compare: get_template_values takes a path')
def _(t):
    found = []
    babel.traverse(babel.parse('f(1)\n'), {'Call': found.append})
    t.ok(compare.get_template_values(found[0], 'f(__a)') is not None)
    t.end()


@test('compare: root_name gives the node name of a template')
def _(t):
    result = compare.root_name('f(__a)')
    t.equal(result, 'Call')
    t.end()


@test('compare: compare gives True when the template matches')
def _(t):
    t.ok(compare.compare(_call('f(1)\n'), 'f(__a)'))
    t.end()


@test('compare: compare gives False for another node')
def _(t):
    t.not_ok(compare.compare(_call('f(1)\n'), 'g(__a)'))
    t.end()


DEF = '@test(__args)\ndef __name(t):\n    __body'
SOURCE = '\n\n# c\n@test("a: b")  # d\ndef f(t):\n    t.ok(1)  # e\n    t.end()\n'


def _statement(source, name):
    found = []
    babel.traverse(babel.parse(source), {name: found.append})
    return found[0].node


def _def_values(source, template=DEF):
    return compare.get_template_values(_statement(source, 'FunctionDef'), template)


@test('compare: root_name gives the node name of a statement template')
def _(t):
    result = compare.root_name(DEF)
    t.equal(result, 'FunctionDef')
    t.end()


@test('compare: get_template_values matches a statement template')
def _(t):
    result = sorted(_def_values(SOURCE))
    expected = ['__args', '__body', '__name']
    t.deep_equal(result, expected)
    t.end()


@test('compare: get_template_values gives the statements for __body')
def _(t):
    result = len(_def_values(SOURCE)['__body'])
    t.equal(result, 2)
    t.end()


@test('compare: get_template_values gives the name for a placeholder in a statement')
def _(t):
    result = _def_values(SOURCE)['__name'].value
    t.equal(result, 'f')
    t.end()


@test('compare: get_template_values ignores the lines and the comments around a statement')
def _(t):
    t.ok(_def_values(SOURCE) is not None)
    t.end()


@test('compare: get_template_values gives None for a def when the template is async')
def _(t):
    t.not_ok(_def_values(SOURCE, '@test(__args)\nasync def __name(t):\n    __body'))
    t.end()


@test('compare: get_template_values matches an async def')
def _(t):
    source = '@test("a")\nasync def f(t):\n    pass\n'
    t.ok(_def_values(source, '@test(__args)\nasync def __name(t):\n    __body') is not None)
    t.end()


@test('compare: get_template_values gives None for a def with no decorator')
def _(t):
    t.not_ok(_def_values('def f(t):\n    pass\n'))
    t.end()


@test('compare: get_template_values finds the end after __body')
def _(t):
    result = _def_values(SOURCE, '@test(__args)\ndef __name(t):\n    __body\n    t.end()')
    t.equal(len(result['__body']), 1)
    t.end()


@test('compare: get_template_values gives None when nothing is left after __body')
def _(t):
    source = '@test("a")\ndef f(t):\n    t.ok(1)\n'
    t.not_ok(_def_values(source, '@test(__args)\ndef __name(t):\n    __body\n    t.end()'))
    t.end()


@test('compare: get_template_values gives None for a one line body')
def _(t):
    t.not_ok(_def_values('@test("a")\ndef f(t): pass\n'))
    t.end()


@test('compare: get_template_values uses a placeholder for one statement')
def _(t):
    line = _statement('expected = t.end()\n', 'SimpleStatementLine')
    result = sorted(compare.get_template_values(line, '__a = t.end()'))
    expected = ['__a']
    t.deep_equal(result, expected)
    t.end()


@test('compare: compare gives False for a statement of another kind')
def _(t):
    line = _statement('expected = t.ok()\n', 'SimpleStatementLine')
    t.not_ok(compare.compare(line, '__a = t.end()'))
    t.end()


def _params(source, template, name='FunctionDef'):
    return compare.get_template_values(_statement(source, name), template)


@test('compare: *__a matches a def with a star parameter')
def _(t):
    result = _params('def f(*args):\n    pass\n', 'def f(*__a):\n    __body')
    t.equal(result['__a'].name.value, 'args')
    t.end()


@test('compare: *__a does not match a def with no star parameter')
def _(t):
    t.not_ok(_params('def f():\n    pass\n', 'def f(*__a):\n    __body'))
    t.end()


@test('compare: *__a does not match a def with a bare star')
def _(t):
    t.not_ok(_params('def f(*, a):\n    pass\n', 'def f(*__a, a):\n    __body'))
    t.end()


@test('compare: *__a does not match a def with a double-star parameter only')
def _(t):
    t.not_ok(_params('def f(**k):\n    pass\n', 'def f(*__a):\n    __body'))
    t.end()


@test('compare: a template with no star parameter still matches a def with one')
def _(t):
    t.ok(_params('def f(*args):\n    pass\n', 'def f():\n    __body') is not None)
    t.end()


@test('compare: *__a matches a lambda with a star parameter')
def _(t):
    result = _params('x = lambda *a: 1\n', 'x = lambda *__a: __b', 'SimpleStatementLine')
    expected = ['__a', '__b']
    t.deep_equal(sorted(result), expected)
    t.end()


@test('compare: *__a does not match a lambda with no star parameter')
def _(t):
    t.not_ok(_params('x = lambda: 1\n', 'x = lambda *__a: __b', 'SimpleStatementLine'))
    t.end()


@test('compare: **__b matches a def with a double-star parameter')
def _(t):
    result = _params('def f(**k):\n    pass\n', 'def f(**__b):\n    __body')
    t.equal(result['__b'].name.value, 'k')
    t.end()


@test('compare: **__b does not match a def with no double-star parameter')
def _(t):
    t.not_ok(_params('def f(*a):\n    pass\n', 'def f(*__a, **__b):\n    __body'))
    t.end()


@test('compare: **__b does not match a def with a single star parameter in its place')
def _(t):
    t.not_ok(_params('def f(*k):\n    pass\n', 'def f(**__b):\n    __body'))
    t.end()


@test('compare: *__a and **__b match both parameters of a lambda')
def _(t):
    result = _params('x = lambda *a, **k: 1\n', 'x = lambda *__a, **__b: 1', 'SimpleStatementLine')
    expected = ['__a', '__b']
    t.deep_equal(sorted(result), expected)
    t.end()


@test('compare: *__a is separate from __args')
def _(t):
    result = _params('def f(*a):\n    pass\n', 'def f(*__args):\n    __body')
    expected = ['__args', '__body']
    t.deep_equal(sorted(result), expected)
    t.end()


@test('compare: *__a matches an annotated star parameter')
def _(t):
    result = _params('def f(*a: int):\n    pass\n', 'def f(*__a):\n    __body')
    t.equal(result['__a'].name.value, 'a')
    t.end()


@test('compare: *__a does not match a double-star parameter in its place')
def _(t):
    t.not_ok(_params('x = lambda **k: 1\n', 'x = lambda *__a: 1', 'SimpleStatementLine'))
    t.end()
