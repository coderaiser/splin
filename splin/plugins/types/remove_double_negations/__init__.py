from splin import template
from splin.operator import createTypeChecker, replace_with
from splin.plugins._test_context import is_test


def report():
    return "Remove double 'not'"


def include():
    return ['UnaryOperation']


def filter(path):
    node = path.node
    return _is_negation(node) and _is_negation(node.expression)


def fix(path):
    value = path.node.expression.expression
    if is_test(path):
        replace_with(path, value)
        return
    replace_with(path, template('bool(__a)', {'__a': value}))


_is_negation = createTypeChecker(
    [
        '-: -> !UnaryOperation',
        '+: operator -> Not',
    ]
)
