from splin.operator import is_identical
from splin.types import is_indented_block, is_name, type_of


def _splice(path, body):
    """Put 'body' in the place of the statement."""
    node = path.node
    statements = path.parent.node.body
    index = next(i for i, statement in enumerate(statements) if statement == node)
    is_top = not index and type_of(path.parent.node) == 'Module'
    body[0].leading_lines = [] if is_top else node.leading_lines
    path.parent.node.body = [*statements[:index], *body, *statements[index + 1 :]]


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
    _splice(path, list(path.node.body.body))
