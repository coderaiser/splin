from splin import template
from splin.operator import references, replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import is_name, type_of


def _is_test(path):
    """Is only the truthiness of the value used?"""
    parent = path.parent
    kind = type_of(parent.node)
    if kind in ('If', 'While'):
        return parent.node.test == path.node
    if kind == 'UnaryOperation':
        return type_of(parent.node.operator) == 'Not'
    return kind == 'BooleanOperation' and _is_test(parent)


CONTAINERS = ('dict', 'frozenset', 'list', 'set', 'str', 'tuple')
DISPLAYS = ('Dict', 'DictComp', 'List', 'ListComp', 'Set', 'SetComp', 'SimpleString', 'Tuple')


def report():
    return "Use truthiness instead of 'len()' with zero"


def include():
    return ['Comparison']


def _is_container(value):
    if type_of(value) == 'Call':
        return is_name(value.func) and value.func.value in CONTAINERS
    return type_of(value) in DISPLAYS


def _is_variable(use):
    """Is it not 'x.name' or 'f(name=1)'?"""
    kind = type_of(use.parent.node)
    if kind == 'Attribute':
        return use.parent.node.attr != use.node
    return kind != 'Arg' or use.parent.node.keyword != use.node


def _kinds(path, name):
    """For every place that binds 'name': is it a container for sure?"""
    found = []

    def assign(use):
        for target in use.node.targets:
            if is_name(target.target):
                if target.target.value == name:
                    found.append(_is_container(use.node.value))
                continue
            walk(
                use, {'Name': lambda item: found.append(False) if item.node.value == name else None}
            )

    def param(use):
        if use.node.name.value != name:
            return
        annotation = use.node.annotation
        kind = annotation.annotation if annotation else None
        found.append(bool(kind) and is_name(kind) and kind.value in CONTAINERS)

    scope = scope_of(path)
    walk(scope, {'Assign': assign, 'Param': param})
    used = []
    walk(scope, {'Name': lambda use: used.append(use.node.value == name and _is_variable(use))})
    if sum(used) - len(references(scope, name)) != len(found):
        return []
    return found


def _items(path):
    node = path.node
    if len(node.comparisons) != 1 or type_of(node.left) != 'Call':
        return None
    call, target = node.left, node.comparisons[0]
    if not is_name(call.func) or call.func.value != 'len' or len(call.args) != 1:
        return None
    items = call.args[0].value
    zero = getattr(target.comparator, 'value', None) == '0'
    return items if zero and is_name(items) else None


def filter(path):
    items = _items(path)
    if not items:
        return False
    kind = type_of(path.node.comparisons[0].operator)
    if kind != 'Equal' and not (kind in ('NotEqual', 'GreaterThan') and _is_test(path)):
        return False
    kinds = _kinds(path, items.value)
    return bool(kinds) and all(kinds)


def fix(path):
    items = _items(path)
    is_equal = type_of(path.node.comparisons[0].operator) == 'Equal'
    replace_with(path, template('not __a' if is_equal else '__a', {'__a': items}))
