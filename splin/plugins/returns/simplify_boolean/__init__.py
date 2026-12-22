from splin import template
from splin.operator import remove, replace_with
from splin.types import (
    is_else,
    is_if,
    is_indented_block,
    is_minus,
    is_name,
    is_return,
    is_simple_statement_line,
    type_of,
)

BOOLEANS = ('Comparison', 'UnaryOperation')


def report():
    return 'Simplify boolean return'


def _returned(statement):
    """'True' or 'False' when the statement returns one of them."""
    if not is_simple_statement_line(statement) or len(statement.body) != 1:
        return None
    small = statement.body[0]
    value = getattr(small, 'value', None)
    if not is_return(small) or value is None or not is_name(value):
        return None
    return value.value if value.value in ('True', 'False') else None


def _only(body):
    if not is_indented_block(body) or len(body.body) != 1:
        return None
    return _returned(body.body[0])


def _other(path):
    """The value of the other branch: of 'else', or of the next statement."""
    orelse = path.node.orelse
    if orelse:
        return _only(orelse.body) if is_else(orelse) else None
    statements = path.parent.node.body
    index = statements.index(path.node)
    return _returned(statements[index + 1]) if index + 1 < len(statements) else None


def include():
    return ['If']


def filter(path):
    if is_if(path.parent.node):
        return False
    first = _only(path.node.body)
    return first is not None and _other(path) not in (None, first)


def _expression(test, first):
    if first == 'False':
        is_plain = type_of(test) in ('Name', 'Call', 'Attribute', 'Comparison')
        return template('not __a' if is_plain else 'not (__a)', {'__a': test})
    is_bool = type_of(test) in BOOLEANS and not is_minus(getattr(test, 'operator', test))
    return test if is_bool else template('bool(__a)', {'__a': test})


def fix(path):
    node = path.node
    first = _only(node.body)
    value = _expression(node.test, first)
    statement = template('return __a', {'__a': value}, statement=True)
    if not node.orelse:
        statements = path.parent.node.body
        following = statements.index(node) + 1
        remove(path.parent.get(f'body.{following}'))
    replace_with(path, statement)
