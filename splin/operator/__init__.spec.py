import gc
import weakref
from types import SimpleNamespace

from tapify import test

from splin import babel, operator, splin
from splin.operator import compare


@test('operator: replace_with changes the code')
def _(t):
    root = babel.parse('f(a)\n')
    found = []
    babel.traverse(root, {'Call': found.append})
    operator.replace_with(found[0], babel.template('g(a)'))
    result = babel.generate(root)
    expected = 'g(a)\n'
    t.equal(result, expected)
    t.end()


@test('operator: get_template_values gives the variables of a template')
def _(t):
    found = []
    babel.traverse(babel.parse('f(a)\n'), {'Call': found.append})
    result = list(operator.get_template_values(found[0], 'f(__a)') or {})
    expected = ['__a']
    t.deep_equal(result, expected)
    t.end()


@test('operator: remove deletes the node')
def _(t):
    root = babel.parse('x = 1\ny = 2\n')
    found = []
    babel.traverse(root, {'SimpleStatementLine': found.append})
    operator.remove(found[0])
    result = babel.generate(root)
    expected = 'y = 2\n'
    t.equal(result, expected)
    t.end()


def _removed_small(source, node_type):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {node_type: found.append})
    operator.remove(found[0])
    return babel.generate(root)


@test('operator: remove of a statement alone on its line removes the line')
def _(t):
    result = _removed_small('def f():\n    import os\n\n    return 1\n', 'Import')
    expected = 'def f():\n    return 1\n'
    t.equal(result, expected)
    t.end()


@test('operator: remove of a statement on a shared line keeps the line')
def _(t):
    result = _removed_small('import os; x = 1\n', 'Import')
    expected = 'x = 1\n'
    t.equal(result, expected)
    t.end()


def _add_args(source, node_type, names, **options):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {node_type: found.append})
    changed = operator.add_args(found[0], names, **options)
    return babel.generate(root), changed


@test('operator: add_args adds the missing arguments to a lambda')
def _(t):
    result = _add_args('f = lambda: 0\n', 'Lambda', ['variables', 'path'])
    expected = ('f = lambda variables, path: 0\n', True)
    t.deep_equal(result, expected)
    t.end()


@test('operator: add_args keeps the names it has and adds the rest')
def _(t):
    result = _add_args('f = lambda v: 0\n', 'Lambda', ['variables', 'path'])
    expected = ('f = lambda v, path: 0\n', True)
    t.deep_equal(result, expected)
    t.end()


@test('operator: add_args adds an argument to a def')
def _(t):
    result = _add_args('def f(a):\n    pass\n', 'FunctionDef', ['a', 'b'])
    expected = ('def f(a, b):\n    pass\n', True)
    t.deep_equal(result, expected)
    t.end()


@test('operator: add_args changes nothing when the arguments exist')
def _(t):
    result = _add_args('def f(a, b):\n    pass\n', 'FunctionDef', ['a', 'b'])
    expected = ('def f(a, b):\n    pass\n', False)
    t.deep_equal(result, expected)
    t.end()


@test('operator: add_args adds a keyword-only argument')
def _(t):
    result = _add_args('def f():\n    pass\n', 'FunctionDef', ['push'], keyword_only=True)
    expected = ('def f(*, push):\n    pass\n', True)
    t.deep_equal(result, expected)
    t.end()


@test('operator: add_args adds a keyword-only argument after the ones it has')
def _(t):
    result = _add_args('def f(*, a):\n    pass\n', 'FunctionDef', ['a', 'push'], keyword_only=True)
    expected = ('def f(*, a, push):\n    pass\n', True)
    t.deep_equal(result, expected)
    t.end()


@test('operator: add_args does not add a keyword-only argument twice')
def _(t):
    result = _add_args('def f(*, push):\n    pass\n', 'FunctionDef', ['push'], keyword_only=True)
    expected = ('def f(*, push):\n    pass\n', False)
    t.deep_equal(result, expected)
    t.end()


@test('operator: add_args puts a keyword-only argument after *args')
def _(t):
    result = _add_args('def f(*args):\n    pass\n', 'FunctionDef', ['push'], keyword_only=True)
    expected = ('def f(*args, push):\n    pass\n', True)
    t.deep_equal(result, expected)
    t.end()


def _uses_unbound(source, name):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {'FunctionDef': found.append})
    return operator.uses_unbound(found[0], name)


@test('operator: uses_unbound finds a name that the code reads')
def _(t):
    result = _uses_unbound('def f():\n    path.remove()\n', 'path')
    t.ok(result)
    t.end()


@test('operator: uses_unbound finds nothing when the name is absent')
def _(t):
    result = _uses_unbound('def f():\n    other.remove()\n', 'path')
    t.not_ok(result)
    t.end()


@test('operator: uses_unbound skips the attribute of an object')
def _(t):
    result = _uses_unbound('def f():\n    return os.path.join(self.path)\n', 'path')
    t.not_ok(result)
    t.end()


@test('operator: uses_unbound finds a name before the dot of an attribute')
def _(t):
    result = _uses_unbound('def f():\n    return path.path\n', 'path')
    t.ok(result)
    t.end()


@test('operator: uses_unbound skips the name of a keyword argument')
def _(t):
    result = _uses_unbound('def f():\n    return g(path=1)\n', 'path')
    t.not_ok(result)
    t.end()


@test('operator: uses_unbound finds a name in the value of a keyword argument')
def _(t):
    result = _uses_unbound('def f():\n    return g(a=path)\n', 'path')
    t.ok(result)
    t.end()


@test('operator: uses_unbound finds a name in a positional argument')
def _(t):
    result = _uses_unbound('def f():\n    return g(path)\n', 'path')
    t.ok(result)
    t.end()


@test('operator: uses_unbound finds a name that a for loop reads')
def _(t):
    result = _uses_unbound('def f():\n    for a in path:\n        pass\n', 'path')
    t.ok(result)
    t.end()


@test('operator: uses_unbound skips a name that the code binds')
def _(t):
    binders = [
        'path = 1',
        'path: int = 1',
        'path += 1',
        'for path in a:\n        pass',
        'with a as path:\n        pass',
        'import path',
        'import a as path',
        'from a import path',
        'x = [1 for path in a]',
        'x = (path := 1)',
        'x = lambda path: 0',
        'def path():\n        pass',
        'class path:\n        pass',
    ]
    result = [
        source
        for source in binders
        if _uses_unbound(f'def f():\n    {source}\n    path()\n', 'path')
    ]
    expected = []
    t.deep_equal(result, expected)
    t.end()


def _declare_plugin(declarations):
    return SimpleNamespace(name='declare', rules={'declare': operator.declare(declarations)})


_COMPARE = {'compare': 'from splin.operator import compare'}


@test('operator: declare reports a name the code references but never defines')
def _(t):
    _, places = splin('compare(a, b)\n', fix=False, plugins=[_declare_plugin(_COMPARE)])
    result = [place.message for place in places]
    expected = ["Declare 'compare', it referenced but not defined"]
    t.deep_equal(result, expected)
    t.end()


@test('operator: declare inserts the declaration once')
def _(t):
    code, _ = splin('compare(a, b)\n', plugins=[_declare_plugin(_COMPARE)])
    expected = 'from splin.operator import compare\ncompare(a, b)\n'
    t.equal(code, expected)
    t.end()


@test('operator: declare reports nothing for a name the code ignores')
def _(t):
    _, places = splin('other(a, b)\n', fix=False, plugins=[_declare_plugin(_COMPARE)])
    expected = []
    t.deep_equal(places, expected)
    t.end()


@test('operator: declare keeps the code as is when it already binds the name')
def _(t):
    source = 'compare = 1\ncompare(a, b)\n'
    code, _ = splin(source, plugins=[_declare_plugin(_COMPARE)])
    t.equal(code, source)
    t.end()


@test('operator: declare reports nothing when the code already binds the name')
def _(t):
    source = 'compare = 1\ncompare(a, b)\n'
    _, places = splin(source, fix=False, plugins=[_declare_plugin(_COMPARE)])
    expected = []
    t.deep_equal(places, expected)
    t.end()


@test('operator: declare inserts a single declaration for repeated uses')
def _(t):
    code, _ = splin('compare(a)\ncompare(b)\n', plugins=[_declare_plugin(_COMPARE)])
    expected = 'from splin.operator import compare\ncompare(a)\ncompare(b)\n'
    t.equal(code, expected)
    t.end()


@test('operator: declare inserts a declaration for every missing name')
def _(t):
    declarations = {
        **_COMPARE,
        'remove': 'from splin.operator import remove',
    }
    code, _ = splin('compare(a)\nremove(b)\n', plugins=[_declare_plugin(declarations)])
    expected = (
        'from splin.operator import remove\n'
        'from splin.operator import compare\n'
        'compare(a)\nremove(b)\n'
    )
    t.equal(code, expected)
    t.end()


def _insert_after(source, code, node_type):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {node_type: found.append})
    operator.insert_after(found[0], babel.template(code, statement=True))
    return babel.generate(root)


@test('operator: insert_after adds a statement after the node')
def _(t):
    result = _insert_after('x = 1\nz = 3\n', 'y = 2', 'SimpleStatementLine')
    expected = 'x = 1\ny = 2\nz = 3\n'
    t.equal(result, expected)
    t.end()


@test('operator: insert_after puts two blank lines around a function in a module')
def _(t):
    result = _insert_after('x = 1\n', 'def f():\n    pass', 'SimpleStatementLine')
    expected = 'x = 1\n\n\ndef f():\n    pass\n'
    t.equal(result, expected)
    t.end()


@test('operator: insert_after puts two blank lines after a function in a module')
def _(t):
    result = _insert_after('def f():\n    pass\n', 'x = 1', 'FunctionDef')
    expected = 'def f():\n    pass\n\n\nx = 1\n'
    t.equal(result, expected)
    t.end()


@test('operator: insert_after puts one blank line around a function in a block')
def _(t):
    result = _insert_after('def f():\n    x = 1\n', 'def g():\n    pass', 'SimpleStatementLine')
    expected = 'def f():\n    x = 1\n\n    def g():\n        pass\n'
    t.equal(result, expected)
    t.end()


@test('operator: insert_after works with the path of a function body')
def _(t):
    root = babel.parse('def f():\n    x = 1\n')
    found = []
    babel.traverse(root, {'FunctionDef': found.append})
    operator.insert_after(found[0].get('body.body.0'), babel.template('y = 2', statement=True))
    result = babel.generate(root)
    expected = 'def f():\n    x = 1\n    y = 2\n'
    t.equal(result, expected)
    t.end()


def _insert_before(source, code, node_type, index):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {node_type: found.append})
    operator.insert_before(found[index], babel.template(code, statement=True))
    return babel.generate(root)


@test('operator: insert_before adds a statement before the node')
def _(t):
    result = _insert_before('x = 1\nz = 3\n', 'y = 2', 'SimpleStatementLine', 1)
    expected = 'x = 1\ny = 2\nz = 3\n'
    t.equal(result, expected)
    t.end()


@test('operator: insert_before keeps the comment with its statement')
def _(t):
    result = _insert_before('new = 0\n\n# about old\nold()\n', 'x = 1', 'SimpleStatementLine', 1)
    expected = 'new = 0\nx = 1\n\n# about old\nold()\n'
    t.equal(result, expected)
    t.end()


@test('operator: insert_before puts two blank lines around a function in a module')
def _(t):
    result = _insert_before('x = 1\n', 'def f():\n    pass', 'SimpleStatementLine', 0)
    expected = 'def f():\n    pass\n\n\nx = 1\n'
    t.equal(result, expected)
    t.end()


@test('operator: insert_before moves the blank lines to the new function')
def _(t):
    result = _insert_before(
        'a = 1\n\n\n# about b\nb = 2\n', 'def f():\n    pass', 'SimpleStatementLine', 1
    )
    expected = 'a = 1\n\n\ndef f():\n    pass\n\n\n# about b\nb = 2\n'
    t.equal(result, expected)
    t.end()


@test('operator: insert_before puts one blank line around a function in a block')
def _(t):
    result = _insert_before('def f():\n    x = 1\n', 'def g():\n    pass', 'SimpleStatementLine', 0)
    expected = 'def f():\n    def g():\n        pass\n\n    x = 1\n'
    t.equal(result, expected)
    t.end()


@test('operator: insert_before puts two blank lines before a function after a statement')
def _(t):
    result = _insert_before('x = 1\ny = 2\n', 'def f():\n    pass', 'SimpleStatementLine', 1)
    expected = 'x = 1\n\n\ndef f():\n    pass\n\n\ny = 2\n'
    t.equal(result, expected)
    t.end()


@test('operator: syntax_error gives nothing for valid code')
def _(t):
    t.not_ok(operator.syntax_error('import x\n'))
    t.end()


@test('operator: syntax_error gives the message and the position')
def _(t):
    result = operator.syntax_error('x = 1\nfrom a import\n')
    expected = 'Expected one or more symbol names after import (2:13)'
    t.equal(result, expected)
    t.end()


@test('operator: template_variables gives the variables of a template once, in order')
def _(t):
    result = operator.template_variables('f(__b, __a, __b, __args__c)')
    expected = ['__b', '__a', '__args__c']
    t.deep_equal(result, expected)
    t.end()


@test('operator: template_variables gives nothing for a template without variables')
def _(t):
    result = operator.template_variables('f(a)')
    expected = []
    t.deep_equal(result, expected)
    t.end()


def _is_referenced(source, name):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {'FunctionDef': found.append})
    return operator.is_referenced(found[0], name)


@test('operator: is_referenced finds a name that the code reads')
def _(t):
    t.ok(_is_referenced('def f():\n    x = 1\n    return x\n', 'x'))
    t.end()


@test('operator: is_referenced skips a name that the code only binds')
def _(t):
    t.not_ok(_is_referenced('def f():\n    x = 1\n', 'x'))
    t.end()


@test('operator: is_referenced finds an augmented assignment, it reads the name')
def _(t):
    t.ok(_is_referenced('def f():\n    x = 1\n    x += 1\n', 'x'))
    t.end()


@test('operator: is_referenced finds a name in a global statement')
def _(t):
    t.ok(_is_referenced('def f():\n    global x\n    x = 1\n', 'x'))
    t.end()


@test('operator: is_referenced skips the attribute of an object')
def _(t):
    t.not_ok(_is_referenced('def f():\n    x = 1\n    return a.x\n', 'x'))
    t.end()


@test('operator: is_referenced skips the module name of an import')
def _(t):
    t.not_ok(_is_referenced('def f():\n    import os.path\n', 'os'))
    t.end()


@test('operator: is_referenced skips the module of a from import')
def _(t):
    t.not_ok(_is_referenced('def f():\n    from os.path import join\n', 'os'))
    t.end()


@test('operator: is_referenced skips the name before as')
def _(t):
    t.not_ok(_is_referenced('def f():\n    import os as o\n', 'os'))
    t.end()


@test('operator: is_referenced finds a name before the dot, after the import')
def _(t):
    t.ok(_is_referenced('def f():\n    import os\n    return os.getcwd()\n', 'os'))
    t.end()


def _is_quoted(source, name):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {'FunctionDef': found.append})
    return operator.is_quoted(found[0], name)


@test('operator: is_quoted finds a name in a string')
def _(t):
    t.ok(_is_quoted("def f() -> 'os.PathLike':\n    pass\n", 'os'))
    t.end()


@test('operator: is_quoted skips a name that is a part of a word')
def _(t):
    t.not_ok(_is_quoted("def f():\n    return 'osmosis'\n", 'os'))
    t.end()


@test('operator: is_quoted skips a string with no name')
def _(t):
    t.not_ok(_is_quoted('def f():\n    return 1\n', 'os'))
    t.end()


def _scope_type(source, kind):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {kind: found.append})
    return babel.type_of(operator.scope_of(found[0]).node)


@test('operator: scope_of gives the function around a node')
def _(t):
    result = _scope_type('def f():\n    x = 1\n', 'Assign')
    expected = 'FunctionDef'
    t.equal(result, expected)
    t.end()


@test('operator: scope_of gives the class around a node')
def _(t):
    result = _scope_type('def f():\n    class A:\n        x = 1\n', 'Assign')
    expected = 'ClassDef'
    t.equal(result, expected)
    t.end()


@test('operator: scope_of gives the module around a top-level node')
def _(t):
    result = _scope_type('x = 1\n', 'Assign')
    expected = 'Module'
    t.equal(result, expected)
    t.end()


def _references(source, name):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {'FunctionDef': found.append})
    return [babel.type_of(path.parent.node) for path in operator.references(found[0], name)]


@test('operator: references gives the place of each read')
def _(t):
    result = _references('def f():\n    g(x)\n    return x\n', 'x')
    expected = ['Arg', 'Return']
    t.deep_equal(result, expected)
    t.end()


@test('operator: references skips a name that the code only binds')
def _(t):
    result = _references('def f():\n    x = 1\n', 'x')
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test('operator: references does not count a name of a tuple target as a read')
def _(t):
    found = []
    babel.traverse(
        babel.parse('a, (b, *c) = d\n[e] = f\n(g[h], i.j) = k\n'), {'Module': found.append}
    )
    names = 'abcdefghijk'
    result = [name for name in names if operator.references(found[0], name)]
    expected = ['d', 'f', 'g', 'h', 'i', 'k']
    t.deep_equal(result, expected)
    t.end()


@test('operator: references: the parsed module is freed')
def _(t):
    def read():
        root = babel.parse('a = 1\nprint(a)\n')
        found = []
        babel.traverse(root, {'Module': found.append})
        operator.references(found[0], 'a')
        return weakref.ref(babel.table_of(found[0].node))

    table = read()
    gc.collect()

    t.not_ok(table())
    t.end()


@test('operator: contains: type')
def _(t):
    found = []
    babel.traverse(babel.parse('for a in b:\n    break\n'), {'For': found.append})
    t.ok(operator.contains(found[0], ['Break']))
    t.end()


@test('operator: contains: template')
def _(t):
    found = []
    babel.traverse(babel.parse('def f():\n    await a\n'), {'FunctionDef': found.append})
    t.ok(operator.contains(found[0], ['await __a']))
    t.end()


@test('operator: contains: nothing')
def _(t):
    found = []
    babel.traverse(babel.parse('for a in b:\n    pass\n'), {'For': found.append})
    t.not_ok(operator.contains(found[0], ['Break']))
    t.end()


@test('operator: contains: no items')
def _(t):
    found = []
    babel.traverse(babel.parse('a\n'), {'Name': found.append})
    t.not_ok(operator.contains(found[0], []))
    t.end()


@test('operator: contains: other template of the same type')
def _(t):
    found = []
    babel.traverse(babel.parse('def f():\n    await a\n'), {'FunctionDef': found.append})
    t.not_ok(operator.contains(found[0], ['await b']))
    t.end()


def _matches(cases):
    return [compare(code, template) for template, code in cases]


@test('operator: compare: __ matches any node')
def _(t):
    result = _matches([('foo(__)', 'foo(1)'), ('foo(__, __)', 'foo(1, 2)')])
    expected = [True, True]
    t.deep_equal(result, expected)
    t.end()


@test('operator: compare: a typed variable matches its node type only')
def _(t):
    cases = [
        ('__identifier', 'x'),
        ('__identifier', '1'),
        ('__identifier', 'None'),
        ('__bool', 'False'),
        ('__bool', '1'),
        ('__object', '{1: 2}'),
        ('__dict', '1'),
        ('__array', '[1]'),
        ('__array', '1'),
    ]
    result = _matches(cases)
    expected = [True, False, False, True, False, True, False, True, False]
    t.deep_equal(result, expected)
    t.end()


@test('operator: compare: a string variable matches and links a string')
def _(t):
    cases = [
        ('x = "__a"', 'x = "hi"'),
        ('x = "__a"', 'x = y'),
        ('f("__a", "__a")', "f('a', 'a')"),
        ('f("__a", "__a")', "f('a', 'b')"),
    ]
    result = _matches(cases)
    expected = [True, False, True, False]
    t.deep_equal(result, expected)
    t.end()


@test('operator: compare: __args works in all lists')
def _(t):
    cases = [
        ('[__args]', '[1, 2]'),
        ('{__args}', '{1: 2}'),
        ('{__args}', '{1, 2}'),
        ('(__args)', '(1, 2)'),
        ('def f(__args):\n    __body', 'def f(a, b=1):\n    pass'),
        ('foo(__args__a, [__args__a])', 'foo(1, 2, [1, 2])'),
        ('foo(__args__a, [__args__a])', 'foo(1, 2, [1, 3])'),
        ('from m import __imports', 'from m import a, b as c'),
    ]
    result = _matches(cases)
    expected = [True, True, True, True, True, True, False, True]
    t.deep_equal(result, expected)
    t.end()


@test('operator: compare: a wildcard string matches any string')
def _(t):
    result = _matches([('f("__")', "f('a')"), ('f("__")', 'f(a)')])
    expected = [True, False]
    t.deep_equal(result, expected)
    t.end()


@test('operator: compare: a captured dunder name links only to itself')
def _(t):
    cases = [('__a and __a', '__debug__ and x'), ('__a and __a', '__debug__ and __debug__')]
    result = _matches(cases)
    expected = [False, True]
    t.deep_equal(result, expected)
    t.end()
