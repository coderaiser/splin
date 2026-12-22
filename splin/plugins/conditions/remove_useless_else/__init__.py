from splin.types import isElse, isIf, isIndentedBlock, isSimpleStatementLine, type_of

JUMPS = ('Break', 'Continue', 'Raise', 'Return')


def report():
    return "Remove useless 'else'"


def include():
    return ['If']


def filter(path):
    orelse = path.node.orelse
    if not orelse or not isElse(orelse) or not isIndentedBlock(orelse.body):
        return False
    is_elif = isIf(path.parent.node)
    return not is_elif and _jumps(path.node.body)


def fix(path):
    node = path.node
    block = path.parent.node
    statements = block.body
    index = statements.index(node)
    inner = node.orelse.body.body
    node.orelse = None
    block.body = [*statements[: index + 1], *inner, *statements[index + 1 :]]


def _jumps(body):
    if not isIndentedBlock(body):
        return False
    last = body.body[-1]
    return isSimpleStatementLine(last) and type_of(last.body[-1]) in JUMPS
