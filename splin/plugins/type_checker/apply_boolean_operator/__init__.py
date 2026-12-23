from splin import template
from splin.operator import extract, is_simple, replace_with
from splin.plugins.type_checker._dsl import (
    checker_rules,
    format_dsl,
    is_tuple_of,
    parse_dsl,
    text_of,
    traverse_checkers,
)

_OPERATORS = {'bool': '+', 'not_': '-', 'operator.not_': '-'}


_FLIP = {'+': '-', '-': '+'}


def report(path):
    return f"Apply boolean operator: '{_merged(path)}'"


def fix(path):
    quote = path.node.elements[0].value.value[0]
    replace_with(path, template(f'{quote}{_merged(path)}{quote}'))


def traverse(*, push):
    def visit(_path, array):
        for rule in checker_rules(array):
            if _merged(rule):
                push(rule)

    return traverse_checkers(visit)


def _merged(rule):
    if not is_tuple_of(rule, 2):
        return None
    check = rule.node.elements[1].value
    text = text_of(rule.get('elements.0.value'))
    parsed = parse_dsl(text) if text else None
    if not parsed or not is_simple(check) or str(extract(check)) not in _OPERATORS:
        return None
    sign, selector, negation = parsed
    result = _OPERATORS[extract(check)]
    if negation:
        result = _FLIP[result]
    if not selector:
        return f'{sign}: -> {result}'
    return format_dsl(sign, selector, result)
