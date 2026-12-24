from splin import template
from splin.operator import createTypeChecker
from splin.operator import traverse as walk
from splin.types import isSimpleStatementLine, type_of

JUMPS = ('Break', 'Continue', 'Raise', 'Return')


def report():
    return "Use an early 'return' instead of 'else'"


def include():
    return ['If']


def fix(path):
    node = path.node
    block = path.parent.node
    inner = list(node.orelse.body.body)
    lines = [*node.orelse.leading_lines, *inner[0].leading_lines]
    inner[0].leading_lines = [*_blank_line(), *[line for line in lines if line.comment]]
    node.body.body = [*node.body.body, template('return', statement=True)]
    node.orelse = None
    block.body = [*block.body, *inner]


isNoted = createTypeChecker(
    [
        '+: header.comment -> +',
        '+: footer -> +',
    ]
)


def isReturning(path):
    found = []
    walk(path, {'Return': found.append})
    return bool(found)


def _blank_line():
    block = template('if a:\n    pass\n\n    pass\n', statement=True).body
    return block.body[1].leading_lines


def jumps(body):
    last = body.body[-1]
    return isSimpleStatementLine(last) and type_of(last.body[-1]) in JUMPS


def isFollowed(path):
    return path.parent.node.body[-1] != path.node


filter = createTypeChecker(
    [
        ('-: node.orelse -> !Else',),
        ('-: node.orelse.body -> !IndentedBlock',),
        ('-: parent.parent.node -> !FunctionDef',),
        ('-', isFollowed),
        ('-: node.body', jumps),
        ('-', isReturning),
        ('+: node.orelse.body -> !', isNoted),
    ]
)
