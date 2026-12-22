from splin import template
from splin.operator import traverse as walk
from splin.types import isElse, isFunctionDef, isIndentedBlock, isSimpleStatementLine, type_of

JUMPS = ('Break', 'Continue', 'Raise', 'Return')


def report():
    return "Use an early 'return' instead of 'else'"


def include():
    return ['If']


def filter(path):
    node = path.node
    orelse = node.orelse
    if not orelse or not isElse(orelse) or not isIndentedBlock(orelse.body):
        return False
    block = path.parent.node
    function = path.parent.parent
    if not function or not isFunctionDef(function.node) or block.body[-1] != node:
        return False
    return not _jumps(node.body) and not _is_returning(path) and not _is_noted(orelse.body)


def fix(path):
    node = path.node
    block = path.parent.node
    inner = list(node.orelse.body.body)
    lines = [*node.orelse.leading_lines, *inner[0].leading_lines]
    inner[0].leading_lines = [*_blank_line(), *[line for line in lines if line.comment]]
    node.body.body = [*node.body.body, template('return', statement=True)]
    node.orelse = None
    block.body = [*block.body, *inner]


def _is_noted(body):
    return bool(body.header.comment or body.footer)


def _is_returning(path):
    found = []
    walk(path, {'Return': found.append})
    return bool(found)


def _blank_line():
    block = template('if a:\n    pass\n\n    pass\n', statement=True).body
    return block.body[1].leading_lines


def _jumps(body):
    last = body.body[-1]
    return isSimpleStatementLine(last) and type_of(last.body[-1]) in JUMPS
