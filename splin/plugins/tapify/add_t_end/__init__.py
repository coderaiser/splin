from splin import template
from splin.operator import createTypeChecker
from splin.plugins.tapify._statements import (
    ends_with_callback,
    has_t_end_inside_with,
    is_awaited_t_call,
    is_t_end,
    is_t_end_assign,
)

DECORATORS = ('test', 'test.only', 'test.skip')
KEYWORDS = ('', 'async ')
TEMPLATES = tuple(
    f'@{decorator}(__args)\n{keyword}def __name(t):\n    __body'
    for decorator in DECORATORS
    for keyword in KEYWORDS
)


def report():
    return "Add missing 't.end()' at the end of the test"


def match():
    return dict.fromkeys(TEMPLATES, _is_missing)


def replace():
    return dict.fromkeys(TEMPLATES, _transform)


def _is_missing(variables, _path):
    body = variables['__body']
    last = body[-1]
    return not (
        any(is_t_end(statement) for statement in body)
        or is_t_end_assign(last)
        or is_awaited_t_call(last)
        or ends_with_callback(last)
        or has_t_end_inside_with(last)
    )


def _transform(_variables, path):
    block = path.get('body')
    kept = [statement for statement in block.node.body if not _is_pass(statement)]
    block.node.body = [*kept, template('t.end()', statement=True)]


_is_pass = createTypeChecker(
    [
        '-: -> !SimpleStatementLine',
        '+: body.0 -> Pass',
    ]
)
