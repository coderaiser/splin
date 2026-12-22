from splin.plugins.type_checker._dsl import checker_rules, text_of, traverse_checkers
from splin.types import isTuple


def report():
    return "Success path ('+') is absent in Type Checker, all branches route to fail ('-')"


def traverse(*, push):
    def visit(_path, array):
        rules = checker_rules(array)
        if rules and all(_is_fail(rule) for rule in rules):
            push(array)

    return traverse_checkers(visit)


def _is_fail(rule):
    if isTuple(rule) and rule.node.elements:
        rule = rule.get('elements.0.value')
    return (text_of(rule) or '').startswith('-')
