from splin.operator import is_identical, replace_with_multiple
from splin.types import is_else, is_if, is_indented_block, is_name, is_not, is_unary_operation


def report():
    return 'Remove equal branches'


def include():
    return ['If']


def _is_plain(test):
    if is_unary_operation(test) and is_not(test.operator):
        return is_name(test.expression)
    return is_name(test)


def filter(path):
    node = path.node
    other = node.orelse
    if is_if(path.parent.node) or not other or not is_else(other):
        return False
    if not _is_plain(node.test) or not is_indented_block(node.body):
        return False
    return is_identical(node.body, other.body)


def fix(path):
    replace_with_multiple(path, list(path.node.body.body))
