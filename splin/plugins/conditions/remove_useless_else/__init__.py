from splin.operator import createTypeChecker
from splin.types import isSimpleStatementLine, type_of

JUMPS = ('Break', 'Continue', 'Raise', 'Return')


def report():
    return "Remove useless 'else'"


def include():
    return ['If']


def fix(path):
    node = path.node
    block = path.parent.node
    statements = block.body
    index = statements.index(node)
    inner = node.orelse.body.body
    node.orelse = None
    block.body = [*statements[: index + 1], *inner, *statements[index + 1 :]]


def _ends_with_jump(body):
    last = body.body[-1]
    return isSimpleStatementLine(last) and type_of(last.body[-1]) in JUMPS


_jumps = createTypeChecker(
    [
        ('-: -> !IndentedBlock',),
        ('+', _ends_with_jump),
    ]
)


filter = createTypeChecker(
    [
        ('-: node.orelse -> !Else',),
        ('-: node.orelse.body -> !IndentedBlock',),
        ('-: parent.node -> If',),
        ('+: node.body', _jumps),
    ]
)
