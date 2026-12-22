from splin import template
from splin.operator import references, replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import is_float, is_integer, is_name, is_simple_string, type_of


def report():
    return "Use 'get()' instead of the condition"


def include():
    return ['IfExp']


def _is_simple(node):
    return is_name(node) or is_integer(node) or is_float(node) or is_simple_string(node)


def _text(node):
    return (type_of(node), node.value) if _is_simple(node) else None


def _is_dict(value):
    if type_of(value) == 'Call':
        return is_name(value.func) and value.func.value == 'dict'
    return type_of(value) in ('Dict', 'DictComp')


def _is_known(path, name):
    """Is every binding of 'name' a dict?"""
    scope = scope_of(path)
    found, used = [], []

    def assign(use):
        targets = [target.target for target in use.node.targets]
        is_target = any(is_name(target) and target.value == name for target in targets)
        found.extend([_is_dict(use.node.value)] * is_target)

    def param(use):
        if use.node.name.value == name:
            annotation = use.node.annotation
            found.append(
                bool(annotation) and getattr(annotation.annotation, 'value', None) == 'dict'
            )

    walk(
        scope,
        {'Assign': assign, 'Param': param, 'Name': lambda use: used.append(use.node.value == name)},
    )
    is_every = sum(used) - len(references(scope, name)) == len(found)
    return bool(found) and all(found) and is_every


def filter(path):
    node = path.node
    test, value = node.test, node.body
    if type_of(test) != 'Comparison' or len(test.comparisons) != 1:
        return False
    target = test.comparisons[0]
    if type_of(target.operator) != 'In' or type_of(value) != 'Subscript' or len(value.slice) != 1:
        return False
    index = value.slice[0].slice
    mapping = target.comparator
    if type_of(index) != 'Index' or not is_name(mapping) or not _is_simple(node.orelse):
        return False
    key = _text(test.left)
    if not key or key != _text(index.value) or _text(value.value) != _text(mapping):
        return False
    return _is_known(path, mapping.value)


def fix(path):
    node = path.node
    variables = {'__a': node.body.value, '__b': node.test.left, '__c': node.orelse}
    replace_with(path, template('__a.get(__b, __c)', variables))
