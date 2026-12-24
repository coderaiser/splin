from splin import template
from splin.operator import replace_with
from splin.plugins._test_context import is_test
from splin.types import isBooleanOperation, isName, type_of


def report():
    return 'Remove the duplicate operand'


def include():
    return ['BooleanOperation']


def filter(path):
    parent = path.parent.node
    if isBooleanOperation(parent) and type_of(parent.operator) == type_of(path.node.operator):
        return False
    names = _names(path.node)
    return len(set(names)) < len(names) and is_test(path)


def fix(path):
    names = list(dict.fromkeys(_names(path.node)))
    word = ' and ' if type_of(path.node.operator) == 'And' else ' or '
    replace_with(path, template(word.join(names)))


def _operands(node, kind):
    if isBooleanOperation(node) and type_of(node.operator) == kind:
        return [*_operands(node.left, kind), *_operands(node.right, kind)]
    return [node]


def _names(node):
    operands = _operands(node, type_of(node.operator))
    return [item.value for item in operands] if all(map(isName, operands)) else []
