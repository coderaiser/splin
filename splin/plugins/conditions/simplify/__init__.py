from splin.operator import createTypeChecker, is_identical, replace_with_multiple


def report():
    return 'Remove equal branches'


def include():
    return ['If']


def fix(path):
    replace_with_multiple(path, list(path.node.body.body))


isPlain = createTypeChecker(
    [
        '+: -> Name',
        '-: -> !UnaryOperation',
        '-: operator -> !Not',
        '+: expression -> Name',
    ]
)


def hasSameBody(node):
    return is_identical(node.body, node.orelse.body)


filter = createTypeChecker(
    [
        ('-: parent.node -> If',),
        ('-: node.orelse -> !Else',),
        ('-: node.test -> !', isPlain),
        ('-: node.body -> !IndentedBlock',),
        ('+: node', hasSameBody),
    ]
)
