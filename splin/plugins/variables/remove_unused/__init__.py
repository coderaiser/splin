from splin import template
from splin.operator import is_referenced, remove, replace_with, scope_of
from splin.types import (
    isFloat,
    isFunctionDef,
    isInteger,
    isName,
    isSimpleString,
)

DYNAMIC = ('locals', 'vars', 'eval', 'exec')


def report(path):
    return f"'{_variable(path)}' is defined but never used"


def include():
    return ['Assign']


def filter(path):
    return _is_single_name(path) and not _variable(path).startswith('_') and _is_unused(path)


def fix(path):
    value = path.node.value
    if _is_constant(value):
        remove(path)
        return
    replace_with(path, template('__a', {'__a': value}, statement=True).body[0])


def _variable(path):
    return path.node.targets[0].target.value


def _is_single_name(path):
    targets = path.node.targets
    return len(targets) == 1 and isName(targets[0].target) and len(path.parent.node.body) == 1


def _is_unused(path):
    scope = scope_of(path)
    return isFunctionDef(scope.node) and not any(
        is_referenced(scope, name) for name in (_variable(path), *DYNAMIC)
    )


def _is_constant(node):
    return isSimpleString(node) or isInteger(node) or isFloat(node) or isName(node)
