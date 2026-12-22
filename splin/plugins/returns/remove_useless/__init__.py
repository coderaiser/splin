from splin.operator import remove
from splin.operator import traverse as walk
from splin.types import is_name, is_simple_statement_line, type_of

SHORTEST = 2


def report():
    return "Remove useless 'return' at the end of the function"


def include():
    return ['FunctionDef']


def _is_empty(node):
    value = node.value
    return value is None or (is_name(value) and value.value == 'None')


def filter(path):
    statements = path.node.body.body
    if len(statements) < SHORTEST or not is_simple_statement_line(statements[-1]):
        return False
    last = statements[-1].body
    if len(last) != 1 or type_of(last[0]) != 'Return' or not _is_empty(last[0]):
        return False
    returns = []
    walk(path, {'Return': lambda found: returns.append(_is_empty(found.node))})
    return all(returns)


def fix(path):
    remove(path.get(f'body.body.{len(path.node.body.body) - 1}'))
