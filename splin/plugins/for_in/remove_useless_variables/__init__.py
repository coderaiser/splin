from splin import template
from splin.operator import createTypeChecker, get_binding, remove, replace_with, scope_of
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


def isInClass(path):
    return isClassDef(scope_of(path).node)


def isOtherValue(path):
    value = _unpacking(path).value
    return not isName(value) or value.value != path.node.target.value


def isOtherTargets(path):
    targets = _unpacking(path).targets
    return len(targets) != 1 or not _is_names(targets[0].target)


def isUsedOnce(path):
    binding = get_binding(path, path.node.target)
    return binding.constant and binding.references == 1


filter = createTypeChecker(
    [
        ('-: -> !', _unpacking),
        ('-: node.target -> !Name',),
        ('-', isInClass),
        ('-', isOtherValue),
        ('-', isOtherTargets),
        ('+', isUsedOnce),
    ]
)
