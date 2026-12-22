from splin import template
from splin.operator import extract, is_type_exists, replace_with
from splin.plugins.type_checker._dsl import checker_rules, text_of, traverse_checkers
from splin.types import isName, isTuple


def report(path):
    return f"Add missing tuple or arrow: '{_fixed(path)}'"


def fix(path):
    replace_with(path, template(_fixed(path)))


def traverse(*, push):
    def visit(_path, array):
        rules = checker_rules(array)
        if not any(isTuple(rule) or ' -> ' in (text_of(rule) or '') for rule in rules):
            return
        for rule in rules:
            if _fixed(rule):
                push(rule)

    return traverse_checkers(visit)


def _fixed(rule):
    if isName(rule):
        return f"('+', {extract(rule.node)})"
    text = text_of(rule)
    if text and is_type_exists(text):
        return f"'+: -> {text}'"
    return None
