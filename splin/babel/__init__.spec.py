from tapify import test

from splin import babel
from splin.operator import remove, replace_with

SOURCE = 'x = f(a, b)  # c\ny = t.equal(expected, a)\n'


def _calls(source):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {'Call': found.append})
    return root, found


@test('babel: generate returns the source of a parsed tree')
def _(t):
    result = babel.generate(babel.parse(SOURCE))
    t.equal(result, SOURCE)
    t.end()


@test('babel: traverse calls the visitor of each node with that name')
def _(t):
    result = len(_calls(SOURCE)[1])
    t.equal(result, 2)
    t.end()


@test('babel: traverse skips a node with no visitor')
def _(t):
    result = len(_calls('x = 1\n')[1])
    t.equal(result, 0)
    t.end()


@test('babel: path position has a line')
def _(t):
    result = _calls(SOURCE)[1][1].position['line']
    t.equal(result, 2)
    t.end()


@test('babel: path position has a column')
def _(t):
    result = _calls(SOURCE)[1][1].position['column']
    t.equal(result, 4)
    t.end()


@test('babel: a write to a node changes the generated code')
def _(t):
    root, calls = _calls(SOURCE)
    calls[0].node.func.value = 'g'
    result = babel.generate(root)
    expected = 'x = g(a, b)  # c\ny = t.equal(expected, a)\n'
    t.equal(result, expected)
    t.end()


@test('babel: a node reads its own pending change')
def _(t):
    _, calls = _calls(SOURCE)
    calls[0].node.func.value = 'g'
    expected = 'g'
    result = calls[0].node.func.value
    t.equal(result, expected)
    t.end()


@test('babel: a node reads the value of the source')
def _(t):
    _, calls = _calls(SOURCE)
    expected = 'f'
    result = calls[0].node.func.value
    t.equal(result, expected)
    t.end()


@test('babel: a list field reads as a list of nodes')
def _(t):
    _, calls = _calls(SOURCE)
    expected = 'b'
    result = calls[0].node.args[1].value.value
    t.equal(result, expected)
    t.end()


@test('babel: a replace changes the generated code')
def _(t):
    root, calls = _calls(SOURCE)
    replace_with(calls[0], babel.template('g(__a)', {'__a': calls[1].node.args[1]}))
    result = babel.generate(root)
    expected = 'x = g(a)  # c\ny = t.equal(expected, a)\n'
    t.equal(result, expected)
    t.end()


@test('babel: a second replace of one node does not win')
def _(t):
    _, calls = _calls(SOURCE)
    replace_with(calls[0], babel.template('g()'))
    t.not_ok(replace_with(calls[0], babel.template('h()')))
    t.end()


@test('babel: a replace of a node with a field write does not win')
def _(t):
    _, calls = _calls(SOURCE)
    calls[0].node.func = babel.template('h')
    t.not_ok(replace_with(calls[0], babel.template('g()')))
    t.end()


@test('babel: a field write after a replace is ignored')
def _(t):
    root, calls = _calls(SOURCE)
    replace_with(calls[0], babel.template('g()'))
    calls[0].node.func = babel.template('h')
    result = babel.generate(root)
    expected = 'x = g()  # c\ny = t.equal(expected, a)\n'
    t.equal(result, expected)
    t.end()


@test('babel: isName compares the fields')
def _(t):
    _, calls = _calls(SOURCE)
    t.ok(babel.isName(calls[0].node.func, value='f'))
    t.end()


@test('babel: isName fails for another value')
def _(t):
    _, calls = _calls(SOURCE)
    t.not_ok(babel.isName(calls[0].node.func, value='g'))
    t.end()


@test('babel: isCall accepts a node')
def _(t):
    _, calls = _calls(SOURCE)
    t.ok(babel.isCall(calls[0].node))
    t.end()


@test('babel: template puts the source of a variable in the text')
def _(t):
    root, calls = _calls("t.equal(expected, a, 'm')\n")
    variables = {'__a': calls[0].node.args[1], '__b': calls[0].node.args[2]}
    replace_with(calls[0], babel.template('t.equal(__a, expected, __b)', variables))
    result = babel.generate(root)
    expected = "t.equal(a, expected, 'm')\n"
    t.equal(result, expected)
    t.end()


@test('babel: template puts the source of an expression variable in the text')
def _(t):
    root, calls = _calls('f(x.b)\n')
    variables = {'__a': calls[0].node.args[0].value.value}
    replace_with(calls[0], babel.template('g(__a)', variables))
    result = babel.generate(root)
    expected = 'g(x)\n'
    t.equal(result, expected)
    t.end()


@test('babel: template puts the list of arguments in the text')
def _(t):
    root, calls = _calls('f(1, b=2)\n')
    variables = {'__args': calls[0].node.args}
    replace_with(calls[0], babel.template('g(0, __args)', variables))
    result = babel.generate(root)
    expected = 'g(0, 1, b=2)\n'
    t.equal(result, expected)
    t.end()


@test('babel: template puts the empty list of arguments in the text')
def _(t):
    root, calls = _calls('f()\n')
    replace_with(calls[0], babel.template('g(__args)', {'__args': calls[0].node.args}))
    result = babel.generate(root)
    expected = 'g()\n'
    t.equal(result, expected)
    t.end()


@test('babel: predicates check the kind of a node')
def _(t):
    _, calls = _calls("f([1], {}, (1,), 'a', 1.5, 2)\n")
    kinds = [
        check(arg.value)
        for check, arg in zip(
            [
                babel.isList,
                babel.isDict,
                babel.isTuple,
                babel.isSimpleString,
                babel.isFloat,
                babel.isInteger,
            ],
            calls[0].node.args,
            strict=True,
        )
    ]
    t.deep_equal(kinds, [True] * 6)
    t.end()


@test('babel: path get reads a dotted name')
def _(t):
    _, calls = _calls('f(a, b)\n')
    result = calls[0].get('args.1.value').node.value
    expected = 'b'
    t.equal(result, expected)
    t.end()


@test('babel: path get keeps the parent')
def _(t):
    _, calls = _calls('f(a, b)\n')
    t.ok(calls[0].get('args.1').parent is calls[0])
    t.end()


@test('babel: two drafts of one node are equal')
def _(t):
    _, calls = _calls('f(a)\n')
    t.ok(calls[0].node.args[0] == calls[0].node.args[0])
    t.end()


@test('babel: a draft is not equal to a plain value')
def _(t):
    _, calls = _calls('f(a)\n')
    t.not_ok(calls[0].node == 1)
    t.end()


@test('babel: template builds a statement')
def _(t):
    root = babel.parse('import x\n')
    found = []
    babel.traverse(root, {'SimpleStatementLine': found.append})
    replace_with(found[0], babel.template('import y'))
    result = babel.generate(root)
    expected = 'import y\n'
    t.equal(result, expected)
    t.end()


@test('babel: two drafts of one node have one hash')
def _(t):
    _, calls = _calls('f(a)\n')
    result = hash(calls[0].node.args[0])
    t.equal(result, hash(calls[0].node.args[0]))
    t.end()


@test('babel: template with statement builds a statement')
def _(t):
    root = babel.parse('x = 1\n')
    found = []
    babel.traverse(root, {'SimpleStatementLine': found.append})
    replace_with(found[0], babel.template('t.end()', statement=True))
    result = babel.generate(root)
    expected = 't.end()\n'
    t.equal(result, expected)
    t.end()


@test('babel: a replaced statement keeps the blank lines before it')
def _(t):
    root = babel.parse('import os\n\n\nx = 1\n')
    found = []
    babel.traverse(root, {'SimpleStatementLine': found.append})
    replace_with(found[1], babel.template('def f():\n    pass', statement=True))
    result = babel.generate(root)
    expected = 'import os\n\n\ndef f():\n    pass\n'
    t.equal(result, expected)
    t.end()


@test('babel: a replaced statement keeps its own blank lines when it has them')
def _(t):
    root = babel.parse('import os\n\n\nx = 1\n')
    found = []
    babel.traverse(root, {'SimpleStatementLine': found.append})
    replace_with(found[1], babel.template('\ndef f():\n    pass', statement=True))
    result = babel.generate(root)
    expected = 'import os\n\ndef f():\n    pass\n'
    t.equal(result, expected)
    t.end()


@test('babel: a nested change survives a moved node')
def _(t):
    root, calls = _calls('f(a)\ng(b)\n')
    block = root.body
    calls[0].node.args[0].value.value = 'z'
    root.body = [block[1], block[0]]
    result = babel.generate(root)
    expected = 'g(b)\nf(z)\n'
    t.equal(result, expected)
    t.end()


@test('babel: a path knows its parent')
def _(t):
    root = babel.parse('f(a)\n')
    found = []
    babel.traverse(root, {'Name': found.append})
    expected = 'f'
    result = found[0].parent.node.func.value
    t.equal(result, expected)
    t.end()


@test('babel: remove deletes a node from its list')
def _(t):
    root = babel.parse('x = 1\ny = 2\n')
    found = []
    babel.traverse(root, {'SimpleStatementLine': found.append})
    remove(found[0])
    result = babel.generate(root)
    expected = 'y = 2\n'
    t.equal(result, expected)
    t.end()


def _removed(source, node_type, index=0):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {node_type: found.append})
    remove(found[index])
    return babel.generate(root)


@test('babel: remove drops blank lines before the new first statement')
def _(t):
    result = _removed('x = 1\n\n\ndef f():\n    pass\n', 'SimpleStatementLine')
    expected = 'def f():\n    pass\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove keeps a comment before the new first statement')
def _(t):
    result = _removed('x = 1\n\n# keep\ny = 2\n', 'SimpleStatementLine')
    expected = '# keep\ny = 2\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove drops blank lines before the new first statement of a block')
def _(t):
    result = _removed('def f():\n    a()\n\n    b()\n', 'SimpleStatementLine')
    expected = 'def f():\n    b()\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of the only statement leaves an empty module')
def _(t):
    result = _removed('x = 1\n', 'SimpleStatementLine')
    expected = '\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of a not first statement keeps the blank lines')
def _(t):
    result = _removed('x = 1\n\n\ny = 2\n\n\nz = 3\n', 'SimpleStatementLine', 1)
    expected = 'x = 1\n\n\nz = 3\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of the last dict element moves the closing whitespace')
def _(t):
    result = _removed('x = {\n    1: 2,\n    3: 4,\n}\n', 'DictElement', 1)
    expected = 'x = {\n    1: 2,\n}\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of the last dict element keeps no trailing comma if it had none')
def _(t):
    result = _removed('x = {1: 2, 3: 4}\n', 'DictElement', 1)
    expected = 'x = {1: 2}\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of a not last dict element keeps the commas')
def _(t):
    result = _removed('x = {\n    1: 2,\n    3: 4,\n}\n', 'DictElement', 0)
    expected = 'x = {\n    3: 4,\n}\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of the only dict element leaves an empty dict')
def _(t):
    result = _removed('x = {1: 2}\n', 'DictElement')
    expected = 'x = {}\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of the last import name keeps no trailing comma')
def _(t):
    result = _removed('from a import b, c\n', 'ImportAlias', 1)
    expected = 'from a import b\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of the last name of an import in parens keeps the parens')
def _(t):
    result = _removed('from a import (\n    b,\n    c,\n)\n', 'ImportAlias', 1)
    expected = 'from a import (\n    b,\n)\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of the last name of a plain import keeps no trailing comma')
def _(t):
    result = _removed('import a, b\n', 'ImportAlias', 1)
    expected = 'import a\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of the last param keeps no trailing comma')
def _(t):
    result = _removed('def f(a, b):\n    pass\n', 'Param', 1)
    expected = 'def f(a):\n    pass\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of the last argument keeps no trailing comma')
def _(t):
    result = _removed('f(a, b)\n', 'Arg', 1)
    expected = 'f(a)\n'
    t.equal(result, expected)
    t.end()


@test('babel: remove of a not last argument keeps the commas')
def _(t):
    result = _removed('f(a, b)\n', 'Arg', 0)
    expected = 'f(b)\n'
    t.equal(result, expected)
    t.end()


@test('babel: a second remove of one node does not win')
def _(t):
    root = babel.parse('x = 1\n')
    found = []
    babel.traverse(root, {'SimpleStatementLine': found.append})
    remove(found[0])
    t.not_ok(remove(found[0]))
    t.end()


@test('babel: SimpleWhitespace builds a node for a field')
def _(t):
    root = babel.parse('x = 1  # c\n')
    found = []
    babel.traverse(root, {'TrailingWhitespace': found.append})
    found[0].node.comment = None
    found[0].node.whitespace = babel.SimpleWhitespace()
    result = babel.generate(root)
    expected = 'x = 1\n'
    t.equal(result, expected)
    t.end()


@test('babel: parse_expression gives a node')
def _(t):
    result = babel.type_of(babel.parse_expression('f(a)'))
    expected = 'Call'
    t.equal(result, expected)
    t.end()


@test('babel: is_node tells a node from a plain value')
def _(t):
    result = [babel.is_node(babel.parse_expression('f')), babel.is_node('f'), babel.is_node(None)]
    expected = [True, False, False]
    t.deep_equal(result, expected)
    t.end()


@test('babel: keys skips the fields of the format')
def _(t):
    result = babel.keys(babel.parse_expression('(f)(a)'))
    expected = ['func', 'args']
    t.deep_equal(result, expected)
    t.end()


@test('babel: parse_statement gives a node of a statement')
def _(t):
    result = babel.type_of(babel.parse_statement('@a\ndef f(t):\n    pass\n'))
    expected = 'FunctionDef'
    t.equal(result, expected)
    t.end()


@test('babel: keys skips the lines, the header, and the indent of a statement')
def _(t):
    result = babel.keys(babel.parse_statement('@a\ndef f(t):\n    pass\n'))
    expected = [
        'name',
        'params',
        'body',
        'decorators',
        'returns',
        'asynchronous',
        'type_parameters',
    ]
    t.deep_equal(result, expected)
    t.end()


@test('babel: keys skips the trailing whitespace of a line')
def _(t):
    result = babel.keys(babel.parse_statement('f(a)\n'))
    expected = ['body']
    t.deep_equal(result, expected)
    t.end()


@test('babel: isLambda checks the kind of a node')
def _(t):
    result = [
        babel.isLambda(babel.parse_expression('lambda: 1')),
        babel.isLambda(babel.parse_expression('f')),
    ]
    expected = [True, False]
    t.deep_equal(result, expected)
    t.end()


@test('babel: template keeps the indent of a multiline body')
def _(t):
    root = babel.parse('def f():\n    if x:\n        y = 1\n    return y\n')
    found = []
    babel.traverse(root, {'FunctionDef': found.append})
    body = found[0].node.body.body
    replace_with(found[0], babel.template('def g():\n    __body', {'__body': body}, statement=True))
    result = babel.generate(root)
    expected = 'def g():\n    if x:\n        y = 1\n    return y\n'
    t.equal(result, expected)
    t.end()


@test('babel: a field set on a template stays when the template is inserted')
def _(t):
    root = babel.parse('import os\n\n\ndef f():\n    pass\n')
    added = babel.template('def g():\n    pass', statement=True)
    added.leading_lines = root.body[1].leading_lines
    root.body = [root.body[0], added, root.body[1]]
    result = babel.generate(root)
    expected = 'import os\n\n\ndef g():\n    pass\n\n\ndef f():\n    pass\n'
    t.equal(result, expected)
    t.end()


def _inner_names():
    root = babel.parse('a\ndef f(b):\n    return c\n')
    found = []
    babel.traverse(root, {'FunctionDef': found.append})
    names = []
    babel.traverse(found[0].node, {'Name': names.append})
    return names


@test('babel: traverse of a part of the tree visits only that part')
def _(t):
    result = [item.node.value for item in _inner_names()]
    expected = ['f', 'b', 'c']
    t.deep_equal(result, expected)
    t.end()


@test('babel: traverse of a part of the tree starts the parents at that part')
def _(t):
    result = _inner_names()[0].parent
    t.not_ok(result.parent)
    t.end()


@test('babel: traverse calls visitors of different types in the order of the code')
def _(t):
    root = babel.parse('f(a)\n')
    found = []
    babel.traverse(
        root,
        {'Name': lambda path: found.append('Name'), 'Call': lambda path: found.append('Call')},
    )
    expected = ['Call', 'Name', 'Name']
    t.deep_equal(found, expected)
    t.end()


@test('babel: traverse of a node with no tree visits it')
def _(t):
    node = babel.parse_expression('f(a)')
    found = []
    babel.traverse(node, {'Name': found.append})
    result = len(found)
    t.equal(result, 2)
    t.end()


@test('babel: traverse of a node put in the tree visits it')
def _(t):
    root = babel.parse('x = 1\n')
    root.body[0].body[0].value = babel.parse_expression('f(a)')
    found = []
    babel.traverse(root.body[0].body[0].value, {'Name': found.append})
    result = len(found)
    t.equal(result, 2)
    t.end()


@test('babel: a statement added to a block that was moved goes with the block')
def _(t):
    root = babel.parse('if a:\n    b()\n    c()\n')
    found = []
    babel.traverse(root, {'Module': found.append, 'If': found.append})
    module, check = found
    statements = check.node.body.body
    module.node.body = [*statements]
    check.node.body.body = [statements[0], babel.template('d()', statement=True), statements[1]]
    result = babel.generate(root)
    expected = 'b()\nd()\nc()\n'
    t.equal(result, expected)
    t.end()


@test('babel: a block that was moved only in part is left as it is')
def _(t):
    root = babel.parse('if a:\n    b()\n    c()\n')
    found = []
    babel.traverse(root, {'Module': found.append, 'If': found.append})
    module, check = found
    statements = check.node.body.body
    module.node.body = [statements[0]]
    check.node.body.body = [statements[1]]
    result = babel.generate(root)
    expected = 'b()\n'
    t.equal(result, expected)
    t.end()


@test('babel: a change keeps a star import as it is')
def _(t):
    root = babel.parse('from a import *\nx = 1\n')
    found = []
    babel.traverse(root, {'Integer': found.append})
    replace_with(found[0], babel.template('2'))
    result = babel.generate(root)
    expected = 'from a import *\nx = 2\n'
    t.equal(result, expected)
    t.end()


@test('babel: Asynchronous builds a node for a function')
def _(t):
    tree = babel.parse('def f():\n    pass\n')
    found = []
    babel.traverse(tree, {'FunctionDef': found.append})
    found[0].node.asynchronous = babel.Asynchronous()
    result = babel.generate(tree)
    expected = 'async def f():\n    pass\n'
    t.equal(result, expected)
    t.end()


@test('babel: traverse of a template calls the exit visitor')
def _(t):
    seen = []
    babel.traverse(babel.parse_expression('f(1)'), {'Call': {'exit': seen.append}})
    result = len(seen)
    t.equal(result, 1)
    t.end()


@test('babel: traverse takes a visitor with enter only')
def _(t):
    seen = []
    babel.traverse(babel.parse('f(1)\n'), {'Call': {'enter': seen.append}})
    result = len(seen)
    t.equal(result, 1)
    t.end()


@test('babel: template keeps a dunder name that is not a variable')
def _(t):
    result = babel.template_code(babel.template('[a.__dict__]'))
    expected = '[a.__dict__]'
    t.equal(result, expected)
    t.end()


@test('babel: path.scope.rename renames the binding')
def _(t):
    root = babel.parse('a = 1\nf(a)\n')
    scopes = []
    babel.traverse(root, {'Call': lambda path: scopes.append(path.scope)})
    scopes[0].rename('a', 'b')
    result = babel.generate(root)
    expected = 'b = 1\nf(b)\n'
    t.equal(result, expected)
    t.end()
