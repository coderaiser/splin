import sys

from splin.operator import is_referenced
from splin.operator import traverse as walk
from splin.types import is_simple_statement_line, type_of

name = 'remove-unreachable-code'

JUMPS = ('Break', 'Continue', 'Raise', 'Return')


def report():
    return 'Remove unreachable code'


def _jumps(statement):
    return is_simple_statement_line(statement) and type_of(statement.body[-1]) in JUMPS


def _dead_index(statements):
    return next((i + 1 for i, item in enumerate(statements[:-1]) if _jumps(item)), None)


def _changes_scope(block, index):
    """'yield', 'global' and bindings that are read work even when they never run."""
    found, names = [], []
    for position in range(index, len(block.node.body)):
        statement = block.get(f'body.{position}')
        walk(statement, dict.fromkeys(('Yield', 'Global', 'Nonlocal'), found.append))
        walk(statement, {'AssignTarget': names.append})
    kept = [block.get(f'body.{position}') for position in range(index)]
    bound = [item.node.target.value for item in names if type_of(item.node.target) == 'Name']
    return bool(found) or any(is_referenced(line, used) for line in kept for used in bound)


def traverse(*, push):
    def visit(path):
        index = _dead_index(path.node.body)
        if index is not None and not _changes_scope(path, index):
            push(path.get(f'body.{index}'))

    return {'Module': visit, 'IndentedBlock': visit}


def fix(path):
    block = path.parent.node
    statements = block.body
    block.body = statements[: statements.index(path.node)]


rules = {
    'remove-unreachable-code': sys.modules[__name__],
}
