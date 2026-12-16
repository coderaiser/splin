from splin import operator
from splin.types import is_expr, is_simple_statement_line


def _expression_of(statement):
    if is_simple_statement_line(statement) and is_expr(statement.body[0]):
        return statement.body[0].value
    return None


def _is(statement, template):
    expression = _expression_of(statement)
    return expression is not None and operator.compare(expression, template)


def is_t_call(statement):
    return _is(statement, "t.__a(__args)")


def is_t_end(statement):
    return _is(statement, "t.end()")
