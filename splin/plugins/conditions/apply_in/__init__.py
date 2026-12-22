from splin import template
from splin.operator import extract, is_simple, replace_with
from splin.types import (
    isBooleanOperation,
    isComparison,
    isEqual,
    isFloat,
    isInteger,
    isOr,
    isSimpleString,
    type_of,
)


def _parts(node, operator):
    """'a', 'b' and 'c' of 'a or b or c'."""
    if isBooleanOperation(node) and type_of(node.operator) == operator:
        return [*_parts(node.left, operator), *_parts(node.right, operator)]
    return [node]


def _is_inner(path, operator):
    parent = path.parent.node
    return isBooleanOperation(parent) and type_of(parent.operator) == operator


def report():
    return "Use 'in' instead of a chain of '=='"


def include():
    return ['BooleanOperation']


def _is_equal(node):
    if not isComparison(node) or len(node.comparisons) != 1:
        return False
    target = node.comparisons[0]
    value = target.comparator
    is_literal = isInteger(value) or isFloat(value) or isSimpleString(value)
    is_named = type_of(node.left) in ('Attribute', 'Name') and is_simple(node.left)
    return isEqual(target.operator) and is_literal and is_named


def filter(path):
    if not isOr(path.node.operator) or _is_inner(path, 'Or'):
        return False
    parts = _parts(path.node, 'Or')
    if not all(_is_equal(part) for part in parts):
        return False
    return len({extract(part.left) for part in parts}) == 1


def fix(path):
    parts = _parts(path.node, 'Or')
    values = [part.comparisons[0].comparator for part in parts]
    variables = {'__a': parts[0].left, **{f'__v{i}': value for i, value in enumerate(values)}}
    items = ', '.join(f'__v{i}' for i in range(len(values)))
    replace_with(path, template(f'__a in ({items})', variables))
