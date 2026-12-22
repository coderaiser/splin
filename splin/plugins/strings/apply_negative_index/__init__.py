from splin.operator import extract, is_simple, scope_of
from splin.operator import traverse as walk
from splin.types import is_integer, type_of


def report():
    return "Use a negative index instead of 'len()'"


def _is_named(node):
    return type_of(node) in ('Attribute', 'Name') and is_simple(node)


def _is_mapping(path, name):
    """A key of a dict can be its length."""
    found = []

    def assign(use):
        targets = [target.target for target in use.node.targets]
        is_target = any(_is_named(target) and extract(target) == name for target in targets)
        found.append(is_target and type_of(use.node.value) in ('Dict', 'DictComp'))

    def param(use):
        kind = getattr(use.node.annotation, 'annotation', None)
        found.append(use.node.name.value == name and getattr(kind, 'value', None) == 'dict')

    walk(scope_of(path), {'Assign': assign, 'Param': param})
    return any(found)


def _is_from_end(variables, path):
    items, number = variables['__a'], variables['__b']
    if not _is_named(items) or not is_integer(number) or number.value == '0':
        return False
    return not _is_mapping(path, extract(items))


def match():
    return {'__a[len(__a) - __b]': _is_from_end}


def replace():
    return {'__a[len(__a) - __b]': '__a[-__b]'}
