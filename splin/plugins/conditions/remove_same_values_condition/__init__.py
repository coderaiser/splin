from splin.operator import createTypeChecker, replace_with_multiple, scope_of
from splin.operator import traverse as walk
from splin.types import (
    isCall,
    isComparison,
    isFunctionDef,
    isIf,
    isIndentedBlock,
    isName,
    isSimpleStatementLine,
    type_of,
)

OPPOSITE = {'Is': 'IsNot', 'IsNot': 'Is', 'Equal': 'NotEqual', 'NotEqual': 'Equal'}
JUMPS = ('Break', 'Continue', 'Raise', 'Return')
IDENTITY = ('Is', 'IsNot')


def report():
    return 'Remove the condition that is always true'


def include():
    return ['If']


def filter(path):
    node = path.node
    parts = _parts(node.test)
    if node.orelse or not parts or parts[1] not in OPPOSITE or not hasBlock(path):
        return False
    if not isFunctionDef(scope_of(path).node):
        return False
    body = path.parent.node.body
    if not isinstance(body, list):
        return False
    index = body.index(node)
    for start in range(index):
        if _is_guard(body[start], parts):
            return not _is_changed(path, range(start + 1, index), parts)
    return False


def fix(path):
    replace_with_multiple(path, list(path.node.body.body))


def _parts(test):
    if not isComparison(test) or len(test.comparisons) != 1:
        return None
    target = test.comparisons[0]
    if not isName(test.left) or not isName(target.comparator):
        return None
    return test.left.value, type_of(target.operator), target.comparator.value


def _is_guard(statement, parts):
    if not isIf(statement) or statement.orelse:
        return False
    found = _parts(statement.test)
    left, kind, right = parts
    if found != (left, OPPOSITE[kind], right) or not isIndentedBlock(statement.body):
        return False
    last = statement.body.body[-1]
    return isSimpleStatementLine(last) and type_of(last.body[-1]) in JUMPS


def _is_changed(path, statements, parts):
    left, kind, right = parts
    found = []
    for statement in statements:
        place = path.parent.get(f'body.{statement}')
        walk(place, {'AssignTarget': found.append, 'AugAssign': found.append})
        walk(place, {'NamedExpr': found.append, 'For': found.append})
        if kind not in IDENTITY:
            walk(place, {'Call': found.append})
    return any(isCall(use.node) or _binds(use, (left, right)) for use in found)


def _binds(use, names):
    seen = []
    walk(use.parent if type_of(use.node) == 'AssignTarget' else use, {'Name': seen.append})
    return any(name.node.value in names for name in seen)


hasBlock = createTypeChecker(
    [
        '+: node.body -> IndentedBlock',
    ]
)
