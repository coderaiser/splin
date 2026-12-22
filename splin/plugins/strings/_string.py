from splin.operator import references, scope_of
from splin.operator import traverse as walk
from splin.types import is_attribute, is_name, type_of

METHODS = ('format', 'join', 'lower', 'lstrip', 'replace', 'rstrip', 'strip', 'title', 'upper')


def _is_text(value):
    kind = type_of(value)
    if kind in ('SimpleString', 'FormattedString'):
        return True
    if kind != 'Call':
        return False
    func = value.func
    if is_name(func):
        return func.value == 'str'
    return is_attribute(func) and func.attr.value in METHODS


def is_string(path, name):
    """Is every binding of 'name' a string?"""
    scope = scope_of(path)
    found, used = [], []

    def assign(use):
        targets = [target.target for target in use.node.targets]
        is_target = any(is_name(target) and target.value == name for target in targets)
        found.extend([_is_text(use.node.value)] * is_target)

    def param(use):
        if use.node.name.value == name:
            kind = getattr(use.node.annotation, 'annotation', None)
            found.append(getattr(kind, 'value', None) == 'str')

    def count(use):
        used.append(use.node.value == name)

    walk(scope, {'Assign': assign, 'Param': param, 'Name': count})
    is_every = sum(used) - len(references(scope, name)) == len(found)
    return bool(found) and all(found) and is_every
