from splin import template
from splin.operator import remove, replace_with
from splin.types import isExpr, isSimpleStatementLine, type_of

VALUES = ('Dict', 'List', 'Set', 'Tuple', 'Integer', 'Float', 'SimpleString', 'BinaryOperation')


def report():
    return "Merge the 'return' with the next line"


def include():
    return ['Return']


def filter(path):
    return _value(path) is not None


def fix(path):
    index = _value(path)
    block = path.parent.parent
    value = block.node.body[index].body[0].value
    remove(block.get(f'body.{index}'))
    replace_with(path, template('return __a', {'__a': value}, statement=True).body[0])


def _value(path):
    line = path.parent
    if not isSimpleStatementLine(line.node) or path.node.value or len(line.node.body) != 1:
        return None
    body = line.parent.node.body
    index = body.index(line.node) + 1
    if index == len(body) or not isSimpleStatementLine(body[index]):
        return None
    small = body[index].body[0]
    if len(body[index].body) != 1 or not isExpr(small):
        return None
    return index if type_of(small.value) in VALUES else None
