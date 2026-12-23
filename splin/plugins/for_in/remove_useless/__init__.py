from splin import template
from splin.operator import contains, createTypeChecker


def report():
    return "Avoid useless 'for' over one item"


def include():
    return ['For']


def hasNoJumps(path):
    return not contains(path, ['Break', 'Continue'])


filter = createTypeChecker(
    [
        ('-: node.iter.elements -> -',),
        ('-: node.iter.elements.length', '!=', 1),
        ('-: node.iter.elements.0 -> !Element',),
        ('-: node.orelse -> +',),
        ('-: node.body -> !IndentedBlock',),
        ('-: node.iter -> Set',),
        ('+', hasNoJumps),
    ]
)


def fix(path):
    loop = path.node
    variables = {'__a': loop.target, '__b': loop.iter.elements[0].value}
    assign = template('__a = __b', variables, statement=True)
    assign.leading_lines = loop.leading_lines
    statements = path.parent.node.body
    index = next(i for i, statement in enumerate(statements) if statement == loop)
    body = loop.body.body
    path.parent.node.body = [*statements[:index], assign, *body, *statements[index + 1 :]]
