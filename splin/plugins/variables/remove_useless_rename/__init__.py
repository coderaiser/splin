from splin import template
from splin.operator import createTypeChecker, references, remove, replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import isFunctionDef, type_of

DYNAMIC = ('eval', 'exec', 'locals', 'vars')


def report(path):
    new, old = _names(path)
    return f"Use '{old.value}' instead of its second name '{new.value}'"


def include():
    return ['Assign']


def filter(path):
    if not _is_alias(path):
        return False
    new, old = _names(path)
    scope = scope_of(path)
    if not isFunctionDef(scope.node) or path.parent.parent.parent.node != scope.node:
        return False
    if not _is_param(scope, old.value) or _is_dynamic(scope):
        return False
    if _bindings(scope, new.value) != 1 or _bindings(scope, old.value) != 1:
        return False
    return len(references(scope, new.value)) > 1


def fix(path):
    new, old = _names(path)
    for use in references(scope_of(path), new.value):
        replace_with(use, template(old.value))
    remove(path)


def _names(path):
    return path.node.targets[0].target, path.node.value


def _is_variable(use):
    """Is it not 'x.name' or 'f(name=1)'?"""
    kind = type_of(use.parent.node)
    if kind == 'Attribute':
        return use.parent.node.attr != use.node
    return kind != 'Arg' or use.parent.node.keyword != use.node


def _bindings(scope, name):
    """How many times 'name' is written: every use of it that is not a read."""
    found = []
    walk(scope, {'Name': lambda use: found.append(use.node.value == name and _is_variable(use))})
    return sum(found) - len(references(scope, name))


def _is_param(scope, name):
    return any(param.name.value == name for param in scope.node.params.params)


def _is_dynamic(scope):
    found = []
    kinds = ('AugAssign', 'Del', 'FunctionDef', 'Global', 'Lambda', 'Nonlocal')
    walk(scope.get('body'), dict.fromkeys(kinds, found.append))
    return bool(found) or any(references(scope, name) for name in DYNAMIC)


def _is_public(name):
    return not name.startswith('_')


_is_alias = createTypeChecker(
    [
        ('-: node.targets.length', '!=', 1),
        ('-: parent.node.body.length', '!=', 1),
        ('-: node.targets.0.target -> !Name',),
        ('-: node.value -> !Name',),
        ('+: node.targets.0.target.value ->', _is_public),
    ]
)
