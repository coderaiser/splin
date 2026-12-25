from splin import template
from splin.operator import is_type_exists, replace_with
from splin.plugins.type_checker._dsl import (
    checker_rules,
    format_dsl,
    is_tuple_of,
    parse_dsl,
    text_of,
    traverse_checkers,
)
from splin.types import isName


def report(path):
    return f"Merge tuple of type checker: '{_merged(path)}'"


def fix(path):
    quote = path.node.elements[0].value.value[0]
    replace_with(path, template(f'({quote}{_merged(path)}{quote},)'))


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
    if not parsed or not isName(check):
        return None
    sign, selector, negation = parsed
    if check.value == 'bool':
        return format_dsl(sign, selector, '-' if negation else '+')
    name = check.value.removeprefix('is')
    if name == check.value or not is_type_exists(name):
        return None
    return format_dsl(sign, selector, f'{negation or ""}{name}')
