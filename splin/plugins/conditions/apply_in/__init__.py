from splin import template
from splin.operator import replace_with
from splin.types import is_float, is_integer, is_name, is_simple_string, type_of


def _parts(node, operator):
    """'a', 'b' and 'c' of 'a or b or c'."""
    if type_of(node) == 'BooleanOperation' and type_of(node.operator) == operator:
        return [*_parts(node.left, operator), *_parts(node.right, operator)]
    return [node]


def _is_inner(path, operator):
    parent = path.parent.node
    return type_of(parent) == 'BooleanOperation' and type_of(parent.operator) == operator


def _dotted(node):
    if is_name(node):
        return node.value
    if type_of(node) != 'Attribute':
        return None
    value = _dotted(node.value)
    return f'{value}.{node.attr.value}' if value else None


def report():
    return "Use 'in' instead of a chain of '=='"


def include():
    return ['BooleanOperation']


def _is_equal(node):
    if type_of(node) != 'Comparison' or len(node.comparisons) != 1:
        return False
    target = node.comparisons[0]
    value = target.comparator
    is_literal = is_integer(value) or is_float(value) or is_simple_string(value)
    return type_of(target.operator) == 'Equal' and is_literal and bool(_dotted(node.left))


def filter(path):
    if type_of(path.node.operator) != 'Or' or _is_inner(path, 'Or'):
        return False
    parts = _parts(path.node, 'Or')
    if not all(_is_equal(part) for part in parts):
        return False
    return len({_dotted(part.left) for part in parts}) == 1


def fix(path):
    parts = _parts(path.node, 'Or')
    values = [part.comparisons[0].comparator for part in parts]
    variables = {'__a': parts[0].left, **{f'__v{i}': value for i, value in enumerate(values)}}
    items = ', '.join(f'__v{i}' for i in range(len(values)))
    replace_with(path, template(f'__a in ({items})', variables))
