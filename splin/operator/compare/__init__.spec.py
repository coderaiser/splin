from tapify import test

from splin import babel
from splin.operator.compare import compare, compare_any, get_template_values, root_name

DEF = '@test(__args)\ndef __name(t):\n    __body'
ASYNC_DEF = '@test(__args)\nasync def __name(t):\n    __body'
SOURCE = '\n\n# c\n@test("a: b")  # d\ndef f(t):\n    t.ok(1)  # e\n    t.end()\n'


@test('compare: call')
def _(t):
    t.ok(compare('f(1)', 'f(__a)'))
    t.end()


@test('compare: another callee')
def _(t):
    t.not_ok(compare('f(1)', 'g(__a)'))
    t.end()


@test('compare: another kind of node')
def _(t):
    t.not_ok(compare('f(1)', 'f(__a.b)'))
    t.end()


@test('compare: plain value in place of a node')
def _(t):
    t.not_ok(compare('f(1)', 'f(x=__a)'))
    t.end()


@test('compare: another value')
def _(t):
    t.not_ok(compare('f(1)', 'f(2)'))
    t.end()


@test('compare: template has more arguments')
def _(t):
    t.not_ok(compare('f(1)', 'f(__a, __b)'))
    t.end()


@test('compare: node has more arguments')
def _(t):
    t.not_ok(compare('f(1, 2)', 'f(__a)'))
    t.end()


@test('compare: placeholder inside an expression')
def _(t):
    t.ok(compare('f(a.b)', 'f(__a.b)'))
    t.end()


@test('compare: keyword of an argument')
def _(t):
    t.ok(compare('f(x=a)', 'f(x=__a)'))
    t.end()


@test('compare: spaces of the source')
def _(t):
    t.ok(compare('f( a,b )', 'f(a, b)'))
    t.end()


@test('compare: __args: any arguments')
def _(t):
    t.ok(compare('t.equal(1, 2, 3)', 't.__a(__args)'))
    t.end()


@test('compare: __args: no arguments')
def _(t):
    t.ok(compare('f()', 'f(__args)'))
    t.end()


@test('compare: __args: before the end')
def _(t):
    t.ok(compare('f(1, 2, 3)', 'f(__args, __a)'))
    t.end()


@test('compare: __args: nothing left after')
def _(t):
    t.not_ok(compare('f(1, 2)', 'f(__args, x)'))
    t.end()


@test('compare: path')
def _(t):
    found = []
    babel.traverse(babel.parse('f(1)\n'), {'Call': found.append})
    t.ok(compare(found[0], 'f(__a)'))
    t.end()


@test('compare: statement of another kind')
def _(t):
    t.not_ok(compare('expected = t.ok()', '__a = t.end()'))
    t.end()


@test('compare: statement: placeholder for one statement')
def _(t):
    t.ok(compare('expected = t.end()', '__a = t.end()'))
    t.end()


@test('compare: statement: lines and comments around')
def _(t):
    t.ok(compare(SOURCE, DEF))
    t.end()


@test('compare: statement: async template, def source')
def _(t):
    t.not_ok(compare(SOURCE, ASYNC_DEF))
    t.end()


@test('compare: statement: async')
def _(t):
    t.ok(compare('@test("a")\nasync def f(t):\n    pass\n', ASYNC_DEF))
    t.end()


@test('compare: statement: no decorator')
def _(t):
    t.not_ok(compare('def f(t):\n    pass\n', DEF))
    t.end()


@test('compare: statement: one line body')
def _(t):
    t.not_ok(compare('@test("a")\ndef f(t): pass\n', DEF))
    t.end()


@test('compare: __body: end')
def _(t):
    t.ok(compare(SOURCE, '@test(__args)\ndef __name(t):\n    __body\n    t.end()'))
    t.end()


@test('compare: __body: nothing left after')
def _(t):
    source = '@test("a")\ndef f(t):\n    t.ok(1)\n'
    t.not_ok(compare(source, '@test(__args)\ndef __name(t):\n    __body\n    t.end()'))
    t.end()


@test('compare: *__a: star parameter')
def _(t):
    t.ok(compare('def f(*args):\n    pass', 'def f(*__a):\n    __body'))
    t.end()


@test('compare: *__a: annotated star parameter')
def _(t):
    t.ok(compare('def f(*a: int):\n    pass', 'def f(*__a):\n    __body'))
    t.end()


@test('compare: *__a: no star parameter')
def _(t):
    t.not_ok(compare('def f():\n    pass', 'def f(*__a):\n    __body'))
    t.end()


@test('compare: *__a: bare star')
def _(t):
    t.not_ok(compare('def f(*, a):\n    pass', 'def f(*__a, a):\n    __body'))
    t.end()


@test('compare: *__a: double-star parameter only')
def _(t):
    t.not_ok(compare('def f(**k):\n    pass', 'def f(*__a):\n    __body'))
    t.end()


@test('compare: *__a: async def')
def _(t):
    t.ok(compare('async def f(*a):\n    pass', 'async def f(*__a):\n    __body'))
    t.end()


@test('compare: *__a: lambda')
def _(t):
    t.ok(compare('x = lambda *a: 1', 'x = lambda *__a: __b'))
    t.end()


@test('compare: *__a: lambda with no star parameter')
def _(t):
    t.not_ok(compare('x = lambda: 1', 'x = lambda *__a: __b'))
    t.end()


@test('compare: *__a: lambda with a double-star parameter in its place')
def _(t):
    t.not_ok(compare('x = lambda **k: 1', 'x = lambda *__a: 1'))
    t.end()


@test('compare: no star parameter in the template: matches a star parameter')
def _(t):
    t.ok(compare('def f(*args):\n    pass', 'def f():\n    __body'))
    t.end()


@test('compare: **__b: double-star parameter')
def _(t):
    t.ok(compare('def f(**k):\n    pass', 'def f(**__b):\n    __body'))
    t.end()


@test('compare: **__b: no double-star parameter')
def _(t):
    t.not_ok(compare('def f(*a):\n    pass', 'def f(*__a, **__b):\n    __body'))
    t.end()


@test('compare: **__b: single star parameter in its place')
def _(t):
    t.not_ok(compare('def f(*k):\n    pass', 'def f(**__b):\n    __body'))
    t.end()


@test('compare: *__a, **__b: lambda')
def _(t):
    t.ok(compare('x = lambda *a, **k: 1', 'x = lambda *__a, **__b: 1'))
    t.end()


@test('compare: get_template_values: variables')
def _(t):
    result = sorted(get_template_values('f(1)', 'f(__a)'))
    expected = ['__a']
    t.deep_equal(result, expected)
    t.end()


@test('compare: get_template_values: no match')
def _(t):
    t.not_ok(get_template_values('f(1)', 'g(__a)'))
    t.end()


@test('compare: get_template_values: argument')
def _(t):
    result = get_template_values('f(1)', 'f(__a)')['__a'].value.value
    expected = '1'
    t.equal(result, expected)
    t.end()


@test('compare: get_template_values: name in an expression')
def _(t):
    result = get_template_values('t.equal(1)', 't.__a(1)')['__a'].value
    expected = 'equal'
    t.equal(result, expected)
    t.end()


@test('compare: get_template_values: __args and a placeholder')
def _(t):
    result = sorted(get_template_values('t.equal(1, 2, 3)', 't.__a(__args)'))
    expected = ['__a', '__args']
    t.deep_equal(result, expected)
    t.end()


@test('compare: get_template_values: arguments of __args')
def _(t):
    result = len(get_template_values('f(1, 2, 3)', 'f(__args)')['__args'])
    t.equal(result, 3)
    t.end()


@test('compare: get_template_values: arguments of __args before the end')
def _(t):
    result = len(get_template_values('f(1, 2, 3)', 'f(__args, __a)')['__args'])
    t.equal(result, 2)
    t.end()


@test('compare: get_template_values: after __args')
def _(t):
    result = get_template_values('f(1, 2, 3)', 'f(__args, __a)')
    expected = '3'
    t.equal(result['__a'].value.value, expected)
    t.end()


@test('compare: get_template_values: statement')
def _(t):
    result = sorted(get_template_values(SOURCE, DEF))
    expected = ['__args', '__body', '__name']
    t.deep_equal(result, expected)
    t.end()


@test('compare: get_template_values: statements of __body')
def _(t):
    result = len(get_template_values(SOURCE, DEF)['__body'])
    t.equal(result, 2)
    t.end()


@test('compare: get_template_values: name in a statement')
def _(t):
    result = get_template_values(SOURCE, DEF)['__name'].value
    expected = 'f'
    t.equal(result, expected)
    t.end()


@test('compare: get_template_values: statements before the end of __body')
def _(t):
    result = get_template_values(SOURCE, '@test(__args)\ndef __name(t):\n    __body\n    t.end()')
    t.equal(len(result['__body']), 1)
    t.end()


@test('compare: get_template_values: *__a')
def _(t):
    result = get_template_values('def f(*args):\n    pass', 'def f(*__a):\n    __body')
    expected = 'args'
    t.equal(result['__a'].name.value, expected)
    t.end()


@test('compare: get_template_values: **__b')
def _(t):
    result = get_template_values('def f(**k):\n    pass', 'def f(**__b):\n    __body')
    expected = 'k'
    t.equal(result['__b'].name.value, expected)
    t.end()


@test('compare: get_template_values: *__a is separate from __args')
def _(t):
    result = sorted(get_template_values('def f(*a):\n    pass', 'def f(*__args):\n    __body'))
    expected = ['__args', '__body']
    t.deep_equal(result, expected)
    t.end()


@test('compare: root_name: expression')
def _(t):
    result = root_name('f(__a)')
    expected = 'Call'
    t.equal(result, expected)
    t.end()


@test('compare: root_name: statement')
def _(t):
    result = root_name(DEF)
    expected = 'FunctionDef'
    t.equal(result, expected)
    t.end()


@test('compare: compare_any matches the first template')
def _(t):
    t.ok(compare_any('f(1)', ['f(__a)', 'g(__a)']))
    t.end()


@test('compare: compare_any matches the second template')
def _(t):
    t.ok(compare_any('g(1)', ['f(__a)', 'g(__a)']))
    t.end()


@test('compare: compare_any does not match when no template matches')
def _(t):
    t.not_ok(compare_any('h(1)', ['f(__a)', 'g(__a)']))
    t.end()


@test('compare: compare_any does not match an empty list')
def _(t):
    t.not_ok(compare_any('f(1)', []))
    t.end()


@test('compare: a placeholder that repeats matches the same code')
def _(t):
    t.ok(compare('f(a, a)', 'f(__a, __a)'))
    t.end()


@test('compare: a placeholder that repeats does not match another code')
def _(t):
    t.not_ok(compare('f(a, b)', 'f(__a, __a)'))
    t.end()


@test('compare: a starred placeholder argument is not a slot')
def _(t):
    t.not_ok(compare('f(a)', 'f(*__a)'))
    t.end()


@test('compare: get_template_values: one line body only when asked')
def _(t):
    source = 'for x in y: f()\n'
    template = 'for __a in __b:\n    __body'
    result = [
        bool(get_template_values(source, template)),
        bool(get_template_values(source, template, one_line=True)),
    ]
    expected = [False, True]
    t.deep_equal(result, expected)
    t.end()


@test('compare: get_template_values: one line body against a compound line')
def _(t):
    template = 'for __a in __b:\n    if __c:\n        pass'
    result = get_template_values('for x in y: f()\n', template, one_line=True)
    t.not_ok(result)
    t.end()
