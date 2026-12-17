from tapify import test

from splin import babel, operator


@test('operator: replace_with changes the code')
def _(t):
    root = babel.parse('f(a)\n')
    found = []
    babel.traverse(root, {'Call': found.append})
    operator.replace_with(found[0], babel.template('g(a)'))
    result = babel.generate(root)
    t.equal(result, 'g(a)\n')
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
    t.equal(result, 'y = 2\n')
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
