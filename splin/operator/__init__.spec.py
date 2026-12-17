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
