from splin.operator import remove
from splin.operator import traverse as walk
from splin.types import is_indented_block, is_simple_statement_line, type_of


def report():
    return 'Remove empty condition'


def include():
    return ['If']


def _is_pass(body):
    if not is_indented_block(body) or len(body.body) != 1:
        return False
    line = body.body[0]
    if not is_simple_statement_line(line) or line.leading_lines:
        return False
    return [type_of(small) for small in line.body] == ['Pass']


def _is_empty_else(node):
    return bool(node.orelse) and type_of(node.orelse) == 'Else' and _is_pass(node.orelse.body)


def _is_empty(path):
    node = path.node
    if node.orelse or not _is_pass(node.body) or type_of(path.parent.node) == 'If':
        return False
    calls = []
    walk(path.get('test'), {'Call': calls.append})
    return not calls


def filter(path):
    return _is_empty_else(path.node) or _is_empty(path)


def fix(path):
    if _is_empty_else(path.node):
        path.node.orelse = None
        return
    remove(path)
