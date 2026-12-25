from splin.operator import (
    createTypeChecker,
    get_binding,
    is_referenced,
    remove,
    replace_with,
    scope_of,
)
from splin.types import isFunctionDef, isName

DYNAMIC = ('locals', 'vars', 'eval', 'exec')


def report(path):
    return f"Avoid useless variable '{path.get('value').node.value}'"


def include():
    return ['Return', 'Assign']


def filter(path):
    declaration = _declaration(path)
    return bool(declaration) and not _declaration(declaration)


def fix(path):
    declaration = _declaration(path)
    line = declaration.parent
    comments = line.node.leading_lines
    replace_with(path.get('value'), declaration.node.value)
    if comments:
        path.parent.node.leading_lines = comments
    remove(line)


def _previous(statement):
    body = statement.parent.node.body
    index = next(i for i, item in enumerate(body) if item == statement.node)
    return body[index - 1] if index else None


isSingle = createTypeChecker(
    [
        ('-: -> !SimpleStatementLine',),
        ('+: body.length', '=', 1),
    ]
)


def _declaration(path):
    if not isSetJustBefore(path):
        return None
    scope = scope_of(path)
    if not isFunctionDef(scope.node) or any(is_referenced(scope, name) for name in DYNAMIC):
        return None
    if _is_dead(path, scope):
        return None
    binding = get_binding(path, path.node.value)
    if not binding or binding.kind != 'var' or not binding.constant or binding.references != 1:
        return None
    return binding.path


def _is_dead(path, scope):
    targets = getattr(path.node, 'targets', [])
    target = targets[0].target if len(targets) == 1 else None
    return bool(target) and isName(target) and not is_referenced(scope, target.value)


def isAssignedBefore(path):
    previous = _previous(path.parent)
    if previous is None or not isSingle(previous):
        return False
    targets = getattr(previous.body[0], 'targets', [])
    target = targets[0].target if len(targets) == 1 else None
    return bool(target) and isName(target) and target.value == path.node.value.value


isSetJustBefore = createTypeChecker(
    [
        ('-: node.value -> !Name',),
        ('-: parent.node -> !', isSingle),
        ('+', isAssignedBefore),
    ]
)
