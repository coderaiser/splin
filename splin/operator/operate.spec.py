from tapify import test

from splin import babel
from splin.operator import (
    compare,
    extract,
    get_path_after_imports,
    is_simple,
    replace_with_multiple,
)


def _expression(source):
    return babel.parse_expression(source)


def _first(source, kind):
    tree = babel.parse(source)
    found = []
    babel.traverse(tree, {kind: found.append})
    return tree, found[0]


@test('operator: extract: name and attribute')
def _(t):
    result = [extract(_expression('a')), extract(_expression('a.b.c'))]
    expected = ['a', 'a.b.c']
    t.deep_equal(result, expected)
    t.end()


@test('operator: extract: literals')
def _(t):
    result = [extract(_expression(code)) for code in ("'x'", '10', '1.5')]
    expected = ['x', 10, 1.5]
    t.deep_equal(result, expected)
    t.end()


@test('operator: extract: list and tuple are joined, as in putout')
def _(t):
    result = [extract(_expression(code)) for code in ('[a, [1, b]]', '(a, b)')]
    expected = ['a,1,b', 'a,b']
    t.deep_equal(result, expected)
    t.end()


@test('operator: extract: takes a path')
def _(t):
    _, path = _first('a\n', 'Name')
    result = extract(path)
    expected = 'a'
    t.equal(result, expected)
    t.end()


@test('operator: extract: fails for a call, as in putout')
def _(t):
    try:
        extract(_expression('f()'))
        result = ''
    except TypeError as error:
        result = str(error)
    expected = "'operator.extract(node)' can't read Call"
    t.equal(result, expected)
    t.end()


@test('operator: is_simple: names, literals and attributes')
def _(t):
    result = [is_simple(_expression(code)) for code in ('a', "'x'", '1', '1.5', 'a.b.c')]
    expected = [True, True, True, True, True]
    t.deep_equal(result, expected)
    t.end()


@test('operator: is_simple: not a call and not an attribute of a call')
def _(t):
    result = [is_simple(_expression(code)) for code in ('f()', 'f().b', '[1]')]
    expected = [False, False, False]
    t.deep_equal(result, expected)
    t.end()


@test('operator: replace_with_multiple: puts statements in the place of one')
def _(t):
    tree, path = _first('a\nif x:\n    b\n    c\nd\n', 'If')
    replace_with_multiple(path, list(path.node.body.body))
    result = babel.generate(tree)
    expected = 'a\nb\nc\nd\n'
    t.equal(result, expected)
    t.end()


@test('operator: get_path_after_imports: after the docstring and the imports')
def _(t):
    body = babel.parse('"""d"""\nimport a\nfrom b import c\nx = 1\ny = 2\n').body
    result = get_path_after_imports(body)
    expected = body[3]
    t.ok(result == expected)
    t.end()


@test('operator: get_path_after_imports: after the lazy imports')
def _(t):
    body = babel.parse('import a\nlazy import b\nlazy from c import d\nx = 1\ny = 2\n').body
    result = get_path_after_imports(body)
    expected = body[3]
    t.ok(result == expected)
    t.end()


@test('operator: get_path_after_imports: the last statement, when all are imports, as in putout')
def _(t):
    body = babel.parse('import a\nimport b\n').body
    result = get_path_after_imports(body)
    expected = body[1]
    t.ok(result == expected)
    t.end()


@test('operator: path: find_parent starts at the parent')
def _(t):
    tree = babel.parse('def f():\n    def g():\n        pass\n')
    found = []
    traverse_names = {'FunctionDef': lambda path: found.append(path.find_parent(_is_function))}
    babel.traverse(tree, traverse_names)
    result = [parent and parent.node.name.value for parent in found]
    expected = [None, 'f']
    t.deep_equal(result, expected)
    t.end()


def _is_function(path):
    return babel.isFunctionDef(path.node)


@test('operator: path: find starts at the path itself')
def _(t):
    _, path = _first('def f():\n    pass\n', 'FunctionDef')
    result = path.find(_is_function).node.name.value
    expected = 'f'
    t.equal(result, expected)
    t.end()


@test('operator: path: siblings')
def _(t):
    found = []
    tree = babel.parse('a\nb\nc\n')
    babel.traverse(tree, {'SimpleStatementLine': found.append})
    middle = found[1]
    siblings = [middle.get_prev_sibling(), middle.get_next_sibling()]
    result = [sibling.node.body[0].value.value for sibling in siblings]
    expected = ['a', 'c']
    t.deep_equal(result, expected)
    t.end()


@test('operator: path: no sibling')
def _(t):
    _, path = _first('a\n', 'SimpleStatementLine')
    result = [path.get_prev_sibling(), path.get_next_sibling(), path.parent.get_next_sibling()]
    expected = [None, None, None]
    t.deep_equal(result, expected)
    t.end()


@test('operator: compare: a variable matches an argument and a value')
def _(t):
    result = babel.parse_expression('x[len(x) - 1]')
    t.ok(compare(result, '__a[len(__a) - __b]'))
    t.end()


@test("operator: replace_with_multiple: an empty block gets 'pass'")
def _(t):
    tree, path = _first('if x:\n    if y:\n        z\n', 'If')
    inner = path.get('body.body.0')
    replace_with_multiple(inner, [])
    result = babel.generate(tree)
    expected = 'if x:\n    pass\n'
    t.equal(result, expected)
    t.end()
