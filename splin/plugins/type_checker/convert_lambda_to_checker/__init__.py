from splin import template
from splin.operator import replace_with
from splin.plugins.type_checker._chain import check_of
from splin.plugins.type_checker._dsl import checker_rules, is_tuple_of, text_of, traverse_checkers
from splin.types import isLambda


def report(path):
    return f'Convert lambda to checker: {_converted(path)}'


def fix(path):
    replace_with(path, template(_converted(path)))


def traverse(*, push):
    def visit(_path, array):
        for rule in checker_rules(array):
            if _converted(rule):
                push(rule)

    return traverse_checkers(visit)


def _converted(rule):
    if not is_tuple_of(rule, 2):
        return None
    sign = text_of(rule.get('elements.0.value'))
    function = rule.get('elements.1.value')
    if sign not in ('+', '-') or not isLambda(function):
        return None
    params = function.node.params
    if len(params.params) != 1 or params.kwonly_params:
        return None
    found = check_of(function.get('body'), params.params[0].name.value)
    if not found:
        return None
    selector, negation, name = found
    if not selector and not negation:
        return f"('{sign}', {name})"
    command = ' '.join(part for part in (selector, '-> !' if negation else '') if part)
    return f"('{sign}: {command}', {name})"
