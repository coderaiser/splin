from splin import template
from splin.operator import references, remove, replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import is_function_def, is_name

DYNAMIC = ('eval', 'exec', 'locals', 'vars')
BINDINGS = ('AnnAssign', 'AssignTarget', 'AugAssign', 'CompFor', 'For', 'NamedExpr')


def _names(path):
    return path.node.targets[0].target, path.node.value


def report(path):
    new, old = _names(path)
    return f"Use '{old.value}' instead of its second name '{new.value}'"


def include():
    return ['Assign']


def _bound(scope, name):
    found = []

    def visit(use):
        target = use.node.target
        found.append(is_name(target) and target.value == name)

    walk(scope, dict.fromkeys(BINDINGS, visit))
    return sum(found)


def _is_param(scope, name):
    return any(param.name.value == name for param in scope.node.params.params)


def _is_dynamic(scope):
    found = []
    kinds = ('FunctionDef', 'Global', 'Lambda', 'Nonlocal')
    walk(scope.get('body'), dict.fromkeys(kinds, found.append))
    return bool(found) or any(references(scope, name) for name in DYNAMIC)


def _is_alias(path):
    node = path.node
    if len(node.targets) != 1 or len(path.parent.node.body) != 1:
        return False
    new, old = _names(path)
    return is_name(new) and is_name(old) and not new.value.startswith('_')


def filter(path):
    if not _is_alias(path):
        return False
    new, old = _names(path)
    scope = scope_of(path)
    if not is_function_def(scope.node) or not _is_param(scope, old.value) or _is_dynamic(scope):
        return False
    if _bound(scope, new.value) != 1 or _bound(scope, old.value):
        return False
    return len(references(scope, new.value)) > 1


def fix(path):
    new, old = _names(path)
    for use in references(scope_of(path), new.value):
        replace_with(use, template(old.value))
    remove(path)
