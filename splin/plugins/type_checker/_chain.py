from splin.operator import extract, is_type_exists
from splin.types import (
    isAttribute,
    isCall,
    isInteger,
    isName,
    isNot,
    isSubscript,
    isTuple,
    isUnaryOperation,
)

__all__ = ['check_of', 'instance_of', 'is_negation', 'selector_of']

_NODE_MODULES = ('ast', 'cst', 'libcst')

_ISINSTANCE_ARGS = 2


def is_negation(path):
    return bool(isUnaryOperation(path)) and bool(isNot(path.node.operator))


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


def _type_name(node):
    if not isAttribute(node) or not isName(node.value) or node.value.value not in _NODE_MODULES:
        return None
    name = node.attr.value
    return name if is_type_exists(name) else None


def instance_of(node, root):
    if not isCall(node) or not isName(node.func) or node.func.value != 'isinstance':
        return None
    if len(node.args) != _ISINSTANCE_ARGS or any(arg.keyword or arg.star for arg in node.args):
        return None
    target, kind = (arg.value for arg in node.args)
    selector = selector_of(target, root)
    kinds = [element.value for element in kind.elements] if isTuple(kind) else [kind]
    names = [_type_name(item) for item in kinds]
    if selector is None or not names or None in names:
        return None
    return selector, names


def _is_index(node):
    if not isSubscript(node) or len(node.slice) != 1:
        return False
    value = getattr(node.slice[0].slice, 'value', None)
    return value is not None and bool(isInteger(value))
