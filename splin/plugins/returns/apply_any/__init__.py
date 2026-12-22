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


def _condition(loop):
    body = loop.body
    if not is_indented_block(body) or len(body.body) != 1 or type_of(body.body[0]) != 'If':
        return None
    check = body.body[0]
    if check.orelse or not is_indented_block(check.body) or len(check.body.body) != 1:
        return None
    return check


def _found(path):
    return _returned(_condition(path.node).body.body[0])


def report(path):
    return f"Use '{'any' if _found(path) == 'True' else 'all'}' instead of 'for'"


def include():
    return ['For']


def filter(path):
    loop = path.node
    if loop.orelse or loop.asynchronous or not _condition(loop):
        return False
    statements = path.parent.node.body
    index = statements.index(loop)
    after = _returned(statements[index + 1]) if index + 1 < len(statements) else None
    blockers = []
    walk(path, dict.fromkeys(BLOCKERS, blockers.append))
    return not blockers and {_found(path), after} == {'True', 'False'}


def fix(path):
    loop = path.node
    test = _condition(loop).test
    variables = {'__a': test, '__b': loop.target, '__c': loop.iter}
    if _found(path) == 'True':
        value = template('any(__a for __b in __c)', variables)
    else:
        is_plain = type_of(test) in ('Name', 'Call', 'Attribute', 'Comparison')
        negated = 'not __a' if is_plain else 'not (__a)'
        value = template(f'all({negated} for __b in __c)', variables)
    statement = template('return __a', {'__a': value}, statement=True)
    statements = path.parent.node.body
    remove(path.parent.get(f'body.{statements.index(loop) + 1}'))
    replace_with(path, statement)
