from splin.operator import set_literal_value
from splin.plugins.type_checker._dsl import (
    checker_rules,
    is_tuple_of,
    parse_dsl,
    text_of,
    traverse_checkers,
)

_REVERSED = {'<': '>=', '>': '<=', '<=': '>', '>=': '<'}


def report():
    return 'Reverse comparison'


def fix(path):
    sign, selector, _ = parse_dsl(text_of(path.get('elements.0.value')))
    reversed_sign = _REVERSED[text_of(path.get('elements.1.value'))]
    set_literal_value(path.get('elements.1.value'), reversed_sign)
    set_literal_value(path.get('elements.0.value'), f'{sign}: {selector}')


def traverse(*, push):
    def visit(_path, array):
        for rule in checker_rules(array):
            if _is_reversible(rule):
                push(rule)

    return traverse_checkers(visit)


def _is_reversible(rule):
    if not is_tuple_of(rule, 3):
        return False
    text = text_of(rule.get('elements.0.value'))
    parsed = parse_dsl(text) if text else None
    if not parsed or not parsed[1] or parsed[2] != '!':
        return False
    return text_of(rule.get('elements.1.value')) in _REVERSED
