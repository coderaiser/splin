from splin.operator import is_identical, replace_with_multiple
from splin.types import isElse, isIf, isIndentedBlock, isName, isNot, isUnaryOperation


def report():
    return 'Remove equal branches'


def include():
    return ['If']


def _is_plain(test):
    if isUnaryOperation(test) and isNot(test.operator):
        return isName(test.expression)
    return isName(test)


def filter(path):
    node = path.node
    other = node.orelse
    if isIf(path.parent.node) or not other or not isElse(other):
        return False
    if not _is_plain(node.test) or not isIndentedBlock(node.body):
        return False
    return is_identical(node.body, other.body)


def fix(path):
    replace_with_multiple(path, list(path.node.body.body))
