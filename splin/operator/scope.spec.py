from tapify import test

from splin import babel
from splin.operator import get_binding, get_binding_path, rename


def _paths(source):
    root = babel.parse(source)
    found = {}

    def save(path):
        found.setdefault(babel.type_of(path.node), []).append(path)

    kinds = ['Module', 'FunctionDef', 'ClassDef', 'Lambda', 'Name', 'Pass']
    babel.traverse(root, dict.fromkeys(kinds, save))
    return root, found


def _lines(paths):
    return [path.position['line'] for path in paths]


def _get(source, name, kind='Module'):
    _, found = _paths(source)
    return get_binding(found[kind][0], name)


def _binding(source, name, kind='Module'):
    binding = _get(source, name, kind)
    if not binding:
        return None
    declared = _lines([binding.path, *binding.constant_violations])
    return declared, _lines(binding.reference_paths)


def _shape(source, name, kind='Module'):
    binding = _get(source, name, kind)
    return binding.kind, babel.type_of(binding.path.node)


def _rename(source, old, new, kind='Module', index=0):
    root, found = _paths(source)
    renamed = rename(found[kind][index], old, new)
    return renamed, babel.generate(root)


@test('operator: get_binding: declarations and references')
def _(t):
    result = _binding('a = 1\nf(a)\na = 2\n', 'a')
    expected = ([1, 3], [2])
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: path is the declaration, kind is var')
def _(t):
    result = [_shape(source, 'a') for source in ('a = 1\n', 'a: int = 1\n', 'a, b = c\n')]
    expected = [('var', 'Assign'), ('var', 'AnnAssign'), ('var', 'Assign')]
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: kind and path of a param, a def, a class')
def _(t):
    result = [
        _shape('def f(a):\n    pass\n', 'a', 'FunctionDef'),
        _shape('def a():\n    pass\n', 'a'),
        _shape('class a:\n    pass\n', 'a'),
    ]
    expected = [('param', 'Param'), ('hoisted', 'FunctionDef'), ('let', 'ClassDef')]
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: kind and path of an import')
def _(t):
    sources = ['import a\n', 'from x import a\n', 'import x as a\n']
    result = [_shape(source, 'a') for source in sources]
    expected = [('module', 'Import'), ('module', 'ImportFrom'), ('module', 'ImportAlias')]
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: path of for, with, except and a walrus')
def _(t):
    sources = [
        'for a in b:\n    pass\n',
        'with b as a:\n    pass\n',
        'try:\n    pass\nexcept E as a:\n    pass\n',
        'f(a := 1)\n',
    ]
    result = [_shape(source, 'a')[1] for source in sources]
    expected = ['For', 'WithItem', 'ExceptHandler', 'NamedExpr']
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: augmented assignment is a constant violation')
def _(t):
    result = _binding('a = 1\na += 2\nf(a)\n', 'a')
    expected = ([1, 2], [3])
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: a function sees its own parameters')
def _(t):
    result = _binding('a = 1\ndef f(a):\n    return a\n', 'a', 'FunctionDef')
    expected = ([2], [3])
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: from an inner node')
def _(t):
    result = _binding('def f():\n    a = 1\n    pass\n', 'a', 'Pass')
    expected = ([2], [])
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: a lambda')
def _(t):
    result = _binding('f = lambda a: a\n', 'a', 'Lambda')
    expected = ([1], [1])
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: a def, a class and an import')
def _(t):
    source = 'import os as o\ndef f():\n    pass\nclass C:\n    pass\n'
    result = [_binding(source, name) for name in ('o', 'f', 'C')]
    expected = [([1], []), ([2], []), ([4], [])]
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: unknown and builtin names')
def _(t):
    result = [_binding('print(x)\n', name) for name in ('x', 'print', 'y')]
    expected = [None, None, None]
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: a template has no scope')
def _(t):
    found = []
    babel.traverse(babel.template('f(a)'), {'Name': found.append})
    result = get_binding(found[0], 'a')
    t.not_ok(result)
    t.end()


@test('operator: get_binding: a node added by a rule has no scope')
def _(t):
    _, found = _paths('a = 1\n')
    path = found['Module'][0]
    added = type(path)(babel.template('g(a)'), path)
    result = get_binding(added, 'a')
    t.not_ok(result)
    t.end()


@test('operator: rename: declaration and references')
def _(t):
    result = _rename('a = 1\nf(a)\na += 1\ndel a\n', 'a', 'b')
    expected = (True, 'b = 1\nf(b)\nb += 1\ndel b\n')
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: keeps a shadowing name')
def _(t):
    source = 'a = 1\ndef f(a):\n    return a\nprint(a, x.a, g(a=a))\n'
    expected = 'b = 1\ndef f(a):\n    return a\nprint(b, x.a, g(a=b))\n'
    result = _rename(source, 'a', 'b')
    expected = (True, expected)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: only the scope of the path')
def _(t):
    source = 'a = 1\ndef f(a):\n    return a\n'
    result = _rename(source, 'a', 'b', kind='FunctionDef')
    expected = (True, 'a = 1\ndef f(b):\n    return b\n')
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: a closure')
def _(t):
    source = 'def f():\n    a = 1\n    return lambda: a\n'
    expected = 'def f():\n    b = 1\n    return lambda: b\n'
    result = _rename(source, 'a', 'b', kind='FunctionDef')
    expected = (True, expected)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: global')
def _(t):
    source = 'a = 1\ndef f():\n    global a\n    a = 2\n'
    result = _rename(source, 'a', 'b')
    expected = (True, 'b = 1\ndef f():\n    global b\n    b = 2\n')
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: nonlocal')
def _(t):
    source = 'def f():\n    a = 1\n    def g():\n        nonlocal a\n        a = 2\n    return a\n'
    expected = (
        'def f():\n    b = 1\n    def g():\n        nonlocal b\n        b = 2\n    return b\n'
    )
    result = _rename(source, 'a', 'b', kind='FunctionDef')
    expected = (True, expected)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: an unrelated global stays')
def _(t):
    source = 'def f():\n    a = 1\n    return a\ndef g():\n    global a\n'
    expected = 'def f():\n    b = 1\n    return b\ndef g():\n    global a\n'
    result = _rename(source, 'a', 'b', kind='FunctionDef')
    expected = (True, expected)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: a def and a class')
def _(t):
    result = _rename('def a():\n    pass\na()\n', 'a', 'b')
    expected = (True, 'def b():\n    pass\nb()\n')
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: an import alias')
def _(t):
    source = 'import os as a\nfrom x import y as z, w as a\na.run()\n'
    result = _rename(source, 'a', 'b')
    expected = (True, 'import os as b\nfrom x import y as z, w as b\nb.run()\n')
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: get_binding sees the old tree, a second name is refused')
def _(t):
    root, found = _paths('a = 1\nc = 2\n')
    module = found['Module'][0]
    result = [rename(module, 'a', 'b'), rename(module, 'c', 'b'), babel.generate(root)]
    expected = [True, False, 'b = 1\nc = 2\n']
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: refuses a taken name')
def _(t):
    source = 'a = 1\ndef f():\n    b = 2\n    return a\n'
    result = _rename(source, 'a', 'b')
    expected = (False, source)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: refuses an unknown name')
def _(t):
    source = 'x = 1\n'
    result = _rename(source, 'a', 'b')
    expected = (False, source)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: refuses a keyword')
def _(t):
    source = 'a = 1\n'
    result = _rename(source, 'a', 'class')
    expected = (False, source)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: refuses not an identifier')
def _(t):
    source = 'a = 1\n'
    result = _rename(source, 'a', '1x')
    expected = (False, source)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: refuses an import without an alias')
def _(t):
    source = 'import a\n'
    result = _rename(source, 'a', 'b')
    expected = (False, source)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: refuses a from-import without an alias')
def _(t):
    source = 'from x import a\n'
    result = _rename(source, 'a', 'b')
    expected = (False, source)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: refuses a class attribute')
def _(t):
    source = 'class C:\n    a = 1\n'
    result = _rename(source, 'a', 'b', kind='ClassDef')
    expected = (False, source)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: refuses a name in a string annotation')
def _(t):
    source = "class a:\n    pass\ndef f(x: 'a'):\n    pass\n"
    result = _rename(source, 'a', 'b')
    expected = (False, source)
    t.deep_equal(result, expected)
    t.end()


@test('operator: rename: refuses a name in __all__')
def _(t):
    source = "a = 1\n__all__ = ['a']\n"
    result = _rename(source, 'a', 'b')
    expected = (False, source)
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: the fields of a babel binding')
def _(t):
    binding = _get('a = 1\nf(a)\ng(a)\n', 'a')
    result = [binding.identifier.value, binding.references, binding.referenced, binding.constant]
    expected = ['a', 2, True, True]
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: not referenced and not constant')
def _(t):
    binding = _get('a = 1\na = 2\n', 'a')
    result = [binding.references, binding.referenced, binding.constant]
    expected = [0, False, False]
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding: takes a name node and an attribute, as putout does')
def _(t):
    _, found = _paths('a = 1\na.b.c\n')
    module = found['Module'][0]
    nodes = [babel.template('a'), babel.template('a.b.c'), babel.template('f()')]
    result = [bool(get_binding(module, node)) for node in nodes]
    expected = [True, True, False]
    t.deep_equal(result, expected)
    t.end()


@test('operator: get_binding_path: the path of the binding or None')
def _(t):
    _, found = _paths('a = 1\n')
    module = found['Module'][0]
    path = get_binding_path(module, 'a')
    result = [babel.type_of(path.node), get_binding_path(module, 'x')]
    expected = ['Assign', None]
    t.deep_equal(result, expected)
    t.end()
