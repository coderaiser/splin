from splin.operator import createTypeChecker, remove
from splin.operator import traverse as walk
from splin.types import isIf


def report():
    return 'Remove empty condition'


def include():
    return ['If']


def filter(path):
    return _is_empty_else(path.node) or _is_empty(path)


def fix(path):
    if _is_empty_else(path.node):
        path.node.orelse = None
        return
    remove(path)


_is_pass = createTypeChecker(
    [
        ('-: -> !IndentedBlock',),
        ('-: body.length', '!=', 1),
        ('-: body.0 -> !SimpleStatementLine',),
        ('-: body.0.leading_lines.length', '>', 0),
        ('-: body.0.body.length', '!=', 1),
        ('+: body.0.body.0 -> Pass',),
    ]
)


_is_empty_else = createTypeChecker(
    [
        ('-: orelse -> !Else',),
        ('+: orelse.body', _is_pass),
    ]
)


def _is_empty(path):
    node = path.node
    if node.orelse or not _is_pass(node.body) or isIf(path.parent.node):
        return False
    calls = []
    walk(path.get('test'), {'Call': calls.append})
    return not calls
