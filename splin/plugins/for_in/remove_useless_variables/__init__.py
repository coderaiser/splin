from splin import template
from splin.operator import get_binding, remove, replace_with, scope_of
from splin.types import (
    isAssign,
    isClassDef,
    isIndentedBlock,
    isName,
    isSimpleStatementLine,
    isTuple,
)


def report(path):
    return f"Avoid useless variable '{path.node.target.value}' in 'for'"


def include():
    return ['For']


def filter(path):
    loop = path.node
    assign = _unpacking(path)
    if not assign or not isName(loop.target) or isClassDef(scope_of(path).node):
        return False
    value = assign.value
    if len(assign.targets) != 1 or not isName(value) or value.value != loop.target.value:
        return False
    if not _is_names(assign.targets[0].target):
        return False
    binding = get_binding(path, loop.target)
    return binding.constant and binding.references == 1


def fix(path):
    assign = _unpacking(path)
    line = path.get('body.body.0')
    replace_with(path.get('target'), assign.targets[0].target)
    if len(path.node.body.body) > 1:
        remove(line)
        return

    replace_with(line.get('body.0'), template('pass', statement=True).body[0])


def _is_names(node):
    if isTuple(node):
        return all(_is_names(element.value) for element in node.elements)
    return isName(node)


def _unpacking(path):
    body = path.node.body
    if not isIndentedBlock(body) or not isSimpleStatementLine(body.body[0]):
        return None
    statements = body.body[0].body
    if len(statements) != 1 or not isAssign(statements[0]):
        return None
    return statements[0]
