from splin.operator import compare
from splin.types import is_call, is_expr, is_lambda, is_simple_statement_line, is_with


def expression_of(statement):
    if is_simple_statement_line(statement) and is_expr(statement.body[0]):
        return statement.body[0].value
    return None


def _is(statement, template):
    expression = expression_of(statement)
    return expression is not None and compare(expression, template)


def is_t_call(statement):
    return _is(statement, 't.__a(__args)')


def is_t_end(statement):
    return _is(statement, 't.end()')


def is_t_end_assign(statement):
    return compare(statement, '__a = t.end()')


def is_awaited_t_call(statement):
    return _is(statement, 'await t.__a(__args)')


def ends_with_callback(statement):
    expression = expression_of(statement)
    return (
        expression is not None
        and is_call(expression)
        and bool(expression.args)
        and is_lambda(expression.args[-1].value)
    )


def has_t_end_inside_with(statement):
    return is_with(statement) and any(
        is_t_end(child) or has_t_end_inside_with(child) for child in statement.body.body
    )
