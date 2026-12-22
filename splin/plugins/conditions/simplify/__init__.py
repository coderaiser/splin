from splin.operator import is_identical, replace_with_multiple
from splin.types import is_indented_block, is_name, type_of


def report():
    return 'Remove equal branches'


def include():
    return ['If']


def _is_plain(test):
    if type_of(test) == 'UnaryOperation' and type_of(test.operator) == 'Not':
        return is_name(test.expression)
    return is_name(test)


def filter(path):
    node = path.node
    other = node.orelse
    if type_of(path.parent.node) == 'If' or not other or type_of(other) != 'Else':
        return False
    if not _is_plain(node.test) or not is_indented_block(node.body):
        return False
    return is_identical(node.body, other.body)


def fix(path):
    replace_with_multiple(path, list(path.node.body.body))
