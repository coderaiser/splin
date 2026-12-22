from splin.operator import replace_with
from splin.operator import traverse as walk
from splin.types import is_name, type_of


def report():
    return "Remove useless '.keys()'"


def include():
    return ['For', 'CompFor']


def _mapping(node):
    """'d' of 'd.keys()'."""
    if type_of(node) != 'Call' or node.args or type_of(node.func) != 'Attribute':
        return None
    value = node.func.value
    is_self = is_name(value) and value.value == 'self'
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
