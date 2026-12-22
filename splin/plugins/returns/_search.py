from splin import template
from splin.operator import remove, replace_with
from splin.operator import traverse as walk
from splin.types import is_indented_block, is_name, is_simple_statement_line, type_of

BLOCKERS = ('Await', 'NamedExpr', 'Yield')


def _returned(statement):
    if not is_simple_statement_line(statement) or len(statement.body) != 1:
        return None
    small = statement.body[0]
    value = getattr(small, 'value', None)
    if type_of(small) != 'Return' or value is None or not is_name(value):
        return None
    return value.value if value.value in ('True', 'False') else None


def condition(loop):
    body = loop.body
    if not is_indented_block(body) or len(body.body) != 1 or type_of(body.body[0]) != 'If':
        return None
    check = body.body[0]
    if check.orelse or not is_indented_block(check.body) or len(check.body.body) != 1:
        return None
    return check


def is_search(path, inside, after):
    """Is it 'return inside' on a condition in the loop, and 'return after' after it?"""
    loop = path.node
    if loop.orelse or loop.asynchronous or not condition(loop):
        return False
    statements = path.parent.node.body
    index = statements.index(loop)
    following = _returned(statements[index + 1]) if index + 1 < len(statements) else None
    blockers = []
    walk(path, dict.fromkeys(BLOCKERS, blockers.append))
    found = _returned(condition(loop).body.body[0])
    return not blockers and (found, following) == (inside, after)


def replace_search(path, value):
    statement = template('return __a', {'__a': value}, statement=True)
    statements = path.parent.node.body
    remove(path.parent.get(f'body.{statements.index(path.node) + 1}'))
    replace_with(path, statement)
