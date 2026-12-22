from splin.operator import replace_with
from splin.operator import traverse as walk
from splin.types import isAttribute, isCall, isName


def report():
    return "Remove useless '.keys()'"


def include():
    return ['For', 'CompFor']


def _mapping(node):
    """'d' of 'd.keys()'."""
    if not isCall(node) or node.args or not isAttribute(node.func):
        return None
    value = node.func.value
    is_self = isName(value) and value.value == 'self'
    return value if node.func.attr.value == 'keys' and not is_self else None


def filter(path):
    mapping = _mapping(path.node.iter)
    if not mapping:
        return False
    deleted = []
    walk(path, {'Del': deleted.append})
    return not deleted


def fix(path):
    replace_with(path.get('iter'), path.node.iter.func.value)
