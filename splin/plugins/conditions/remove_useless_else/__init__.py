from splin.types import is_else, is_if, is_indented_block, is_simple_statement_line, type_of

JUMPS = ('Break', 'Continue', 'Raise', 'Return')


def report():
    return "Remove useless 'else'"


def _jumps(body):
    if not is_indented_block(body):
        return False
    last = body.body[-1]
    return is_simple_statement_line(last) and type_of(last.body[-1]) in JUMPS


def include():
    return ['If']


def filter(path):
    orelse = path.node.orelse
    if not orelse or not is_else(orelse) or not is_indented_block(orelse.body):
        return False
    is_elif = is_if(path.parent.node)
    return not is_elif and _jumps(path.node.body)


def fix(path):
    node = path.node
    block = path.parent.node
    statements = block.body
    index = statements.index(node)
    inner = node.orelse.body.body
    node.orelse = None
    block.body = [*statements[: index + 1], *inner, *statements[index + 1 :]]
