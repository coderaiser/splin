from splin.operator import replace_with_multiple
from splin.types import is_indented_block, is_simple_statement_line, type_of


def report():
    return "Remove useless 'try'"


def include():
    return ['Try']


def _is_raise(handler):
    body = handler.body
    if not is_indented_block(body) or len(body.body) != 1:
        return False
    line = body.body[0]
    if not is_simple_statement_line(line) or len(line.body) != 1:
        return False
    small = line.body[0]
    return type_of(small) == 'Raise' and not small.exc


def filter(path):
    node = path.node
    if node.orelse or node.finalbody or not is_indented_block(node.body):
        return False
    return bool(node.handlers) and all(_is_raise(handler) for handler in node.handlers)


def fix(path):
    replace_with_multiple(path, list(path.node.body.body))
