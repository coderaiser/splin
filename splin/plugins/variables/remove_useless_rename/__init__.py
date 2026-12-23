from splin import template
from splin.operator import (
    contains,
    createTypeChecker,
    get_binding,
    references,
    remove,
    replace_with,
    scope_of,
)
from splin.types import isFunctionDef

DYNAMIC = ('eval', 'exec', 'locals', 'vars')


def report(path):
    new, old = _names(path)
    return f"Use '{old.value}' instead of its second name '{new.value}'"


def include():
    return ['Assign']


def filter(path):
    if not isAlias(path):
        return False
    new, old = _names(path)
    scope = scope_of(path)
    if not isFunctionDef(scope.node) or path.parent.parent.parent.node != scope.node:
        return False
    if not _is_param(scope, old.value) or _is_dynamic(scope):
        return False
    if not _is_constant(scope, new.value) or not _is_constant(scope, old.value):
        return False
    return len(references(scope, new.value)) > 1


def fix(path):
    new, old = _names(path)
    for use in references(scope_of(path), new.value):
        replace_with(use, template(old.value))
    remove(path)


def _names(path):
    return path.node.targets[0].target, path.node.value


def _is_constant(scope, name):
    binding = get_binding(scope, name)
    return bool(binding) and binding.constant


def _is_param(scope, name):
    binding = get_binding(scope, name)
    return bool(binding) and binding.kind == 'param'


def _is_dynamic(scope):
    kinds = ('AugAssign', 'Del', 'FunctionDef', 'Global', 'Lambda', 'Nonlocal')
    return contains(scope.get('body'), kinds) or any(references(scope, name) for name in DYNAMIC)


def isPublic(name):
    return not name.startswith('_')


isAlias = createTypeChecker(
    [
        ('-: node.targets.length', '!=', 1),
        ('-: parent.node.body.length', '!=', 1),
        ('-: node.targets.0.target -> !Name',),
        ('-: node.value -> !Name',),
        ('+: node.targets.0.target.value ->', isPublic),
    ]
)
