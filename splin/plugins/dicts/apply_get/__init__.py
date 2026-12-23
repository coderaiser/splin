from splin.operator import createTypeChecker, references, scope_of
from splin.operator import traverse as walk
from splin.types import isName


def report():
    return "Use 'get()' instead of the condition"


def match():
    return {'__a[__b] if __b in __a else __c': _guard}


def replace():
    return {'__a[__b] if __b in __a else __c': '__a.get(__b, __c)'}


_is_simple = createTypeChecker(
    [
        '+: -> Name',
        '+: -> Integer',
        '+: -> Float',
        '+: -> SimpleString',
    ]
)


_is_dict = createTypeChecker(
    [
        ('+: -> Dict',),
        ('+: -> DictComp',),
        ('-: -> !Call',),
        ('-: func -> !Name',),
        ('+: func.value', '=', 'dict'),
    ]
)


def _is_known(path, name):
    """Is every binding of 'name' a dict?"""
    scope = scope_of(path)
    found, used = [], []

    def assign(use):
        targets = [target.target for target in use.node.targets]
        is_target = any(isName(target) and target.value == name for target in targets)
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


def _guard(variables, path):
    key, default, mapping = variables['__b'], variables['__c'], variables['__a']
    if not isName(mapping) or not _is_simple(key) or not _is_simple(default):
        return False
    return _is_known(path, mapping.value)
