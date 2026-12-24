from splin.operator import createTypeChecker


def report():
    return 'Reverse the negated condition'


def include():
    return ['If']


filter = createTypeChecker(
    [
        '-: parent.node -> If',
        '-: node.orelse -> -',
        '-: node.orelse -> !Else',
        '-: node.test -> !UnaryOperation',
        '+: node.test.operator -> Not',
    ]
)


def fix(path):
    node = path.node
    body, other = node.body, node.orelse.body
    node.test = node.test.expression
    node.body = other
    node.orelse.body = body
