from splin.operator import remove
from splin.operator import traverse as walk
from splin.types import isName, isReturn, isSimpleStatementLine

SHORTEST = 2


def report():
    return "Remove useless 'return' at the end of the function"


def include():
    return ['FunctionDef']


def _is_empty(node):
    value = node.value
    return value is None or (isName(value) and value.value == 'None')


def filter(path):
    statements = path.node.body.body
    if len(statements) < SHORTEST or not isSimpleStatementLine(statements[-1]):
        return False
    last = statements[-1].body
    if len(last) != 1 or not isReturn(last[0]) or not _is_empty(last[0]):
        return False
    returns = []
    walk(path, {'Return': lambda found: returns.append(_is_empty(found.node))})
    return all(returns)


def fix(path):
    remove(path.get(f'body.body.{len(path.node.body.body) - 1}'))
