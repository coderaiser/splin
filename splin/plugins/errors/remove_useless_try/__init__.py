from splin.operator import replace_with_multiple
from splin.types import isIndentedBlock, isRaise, isSimpleStatementLine


def report():
    return "Remove useless 'try'"


def include():
    return ['Try']


def _is_raise(handler):
    body = handler.body
    if not isIndentedBlock(body) or len(body.body) != 1:
        return False
    line = body.body[0]
    if not isSimpleStatementLine(line) or len(line.body) != 1:
        return False
    small = line.body[0]
    return isRaise(small) and not small.exc


def filter(path):
    node = path.node
    if node.orelse or node.finalbody or not isIndentedBlock(node.body):
        return False
    return bool(node.handlers) and all(_is_raise(handler) for handler in node.handlers)


def fix(path):
    replace_with_multiple(path, list(path.node.body.body))
