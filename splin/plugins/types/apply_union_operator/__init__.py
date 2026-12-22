from splin import template
from splin.operator import replace_with
from splin.operator import traverse as walk
from splin.types import is_import_star, is_index, is_name, is_simple_string, is_subscript

NAMES = ('Optional', 'Union')


def report():
    return "Use '|' instead of 'Optional' and 'Union'"


def include():
    return ['Annotation']


def _imported(path):
    """The names that the module takes from 'typing'."""
    root = path.find(lambda found: not found.parent)
    found = []

    def visit(use):
        node = use.node
        if getattr(node.module, 'value', None) == 'typing' and not is_import_star(node.names):
            found.extend(alias.name.value for alias in node.names if not alias.asname)

    walk(root, {'ImportFrom': visit})
    return found


def _items(node):
    """The types of 'Optional[x]' and 'Union[x, y]'."""
    if not is_subscript(node) or not is_name(node.value) or node.value.value not in NAMES:
        return None
    indexes = [element.slice for element in node.slice]
    if not all(is_index(index) for index in indexes):
        return None
    values = [index.value for index in indexes]
    if any(is_simple_string(value) for value in values):
        return None
    return values


def filter(path):
    node = path.node.annotation
    return bool(_items(node)) and node.value.value in _imported(path)


def _union(node):
    items = _items(node)
    if not items:
        return node
    parts = [_union(item) for item in items]
    if node.value.value == 'Optional':
        parts.append(template('None'))
    result = parts[0]
    for part in parts[1:]:
        result = template('__a | __b', {'__a': result, '__b': part})
    return result


def fix(path):
    replace_with(path.get('annotation'), _union(path.node.annotation))
