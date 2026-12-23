from splin.operator import createTypeChecker, extract, is_simple, scope_of
from splin.operator import traverse as walk
from splin.types import type_of


def report():
    return "Use a negative index instead of 'len()'"


def match():
    return {'__a[len(__a) - __b]': isFromEnd}


def replace():
    return {'__a[len(__a) - __b]': '__a[-__b]'}


isNamed = createTypeChecker(
    [
        ('+: -> Name',),
        ('-: -> !Attribute',),
        ('+', is_simple),
    ]
)


def _is_mapping(path, name):
    """A key of a dict can be its length."""
    found = []

    def assign(use):
        targets = [target.target for target in use.node.targets]
        is_target = any(isNamed(target) and extract(target) == name for target in targets)
        found.append(is_target and type_of(use.node.value) in ('Dict', 'DictComp'))

    def param(use):
        kind = getattr(use.node.annotation, 'annotation', None)
        found.append(use.node.name.value == name and getattr(kind, 'value', None) == 'dict')

    walk(scope_of(path), {'Assign': assign, 'Param': param})
    return any(found)


def isSequence(variables, path):
    return not _is_mapping(path, extract(variables['__a']))


isFromEnd = createTypeChecker(
    [
        ('-: __a -> !', isNamed),
        ('-: __b -> !Integer',),
        ('-: __b.value', '=', '0'),
        ('+', isSequence),
    ]
)
