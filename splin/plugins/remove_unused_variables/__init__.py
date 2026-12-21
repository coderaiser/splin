import sys

from splin import template
from splin.operator import is_referenced, remove, replace_with
from splin.types import (
    is_class_def,
    is_float,
    is_function_def,
    is_integer,
    is_name,
    is_simple_string,
)

name = 'remove-unused-variables'

DYNAMIC = ('locals', 'vars', 'eval', 'exec')


def _variable(path):
    return path.node.targets[0].target.value


def report(path):
    return f"'{_variable(path)}' is defined but never used"


def include():
    return ['Assign']


def _scope(path):
    found = path
    while found.parent and not (is_function_def(found.node) or is_class_def(found.node)):
        found = found.parent
    return found


def _is_single_name(path):
    targets = path.node.targets
    return len(targets) == 1 and is_name(targets[0].target) and len(path.parent.node.body) == 1


def _is_unused(path):
    scope = _scope(path)
    return is_function_def(scope.node) and not any(
        is_referenced(scope, name) for name in (_variable(path), *DYNAMIC)
    )


def filter(path):
    return _is_single_name(path) and _is_unused(path)


def _is_constant(node):
    return is_simple_string(node) or is_integer(node) or is_float(node) or is_name(node)


def fix(path):
    value = path.node.value
    if _is_constant(value):
        remove(path)
        return
    replace_with(path, template('__a', {'__a': value}, statement=True).body[0])


rules = {
    'remove-unused-variables': sys.modules[__name__],
}
