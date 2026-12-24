from splin.operator import createTypeChecker, extract
from splin.types import (
    isAttribute,
    isCall,
    isInteger,
    isName,
    isSubscript,
)

__all__ = ['check_of', 'is_negation', 'selector_of']


is_negation = createTypeChecker(
    [
        '-: -> !UnaryOperation',
        '+: node.operator -> Not',
    ]
)


def selector_of(node, root):
    parts = []
    while not isName(node):
        if isAttribute(node):
            parts.append(node.attr.value)
        elif _is_index(node):
            parts.append(str(extract(node.slice[0].slice.value)))
        else:
            return None
        node = node.value
    return '.'.join(reversed(parts)) if node.value == root else None


def check_of(path, root):
    negation = is_negation(path)
    node = path.node.expression if negation else path.node
    if not isCall(node) or not isName(node.func) or len(node.args) != 1:
        return None
    arg = node.args[0]
    if arg.keyword or arg.star or node.func.value == root:
        return None
    selector = selector_of(arg.value, root)
    if selector is None:
        return None
    return selector, negation, node.func.value


def _is_index(node):
    if not isSubscript(node) or len(node.slice) != 1:
        return False
    value = getattr(node.slice[0].slice, 'value', None)
    return value is not None and bool(isInteger(value))
