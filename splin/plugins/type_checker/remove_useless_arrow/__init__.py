from splin.operator import set_literal_value
from splin.plugins.type_checker._dsl import (
    checker_rules,
    is_tuple_of,
    text_of,
    traverse_checkers,
)
from splin.types import isTuple


def report(path):
    text = text_of(path)
    return f"Remove useless arrow: '{text}' -> '{_change(text, _is_comparison(path))}'"


def fix(path):
    set_literal_value(path, _change(text_of(path), _is_comparison(path)))


def traverse(*, push):
    def visit(_path, array):
        for rule in checker_rules(array):
            comparison = is_tuple_of(rule, 3)
            string = rule.get('elements.0.value') if isTuple(rule) else rule
            text = text_of(string)
            if text and _change(text, comparison) != text:
                push(string)

    return traverse_checkers(visit)


def _is_comparison(string):
    owner = string.parent
    return is_tuple_of(owner, 3)


def _change(text, comparison):
    text = text.replace('-> ->', '->')
    if not comparison:
        return text
    if '!' not in text:
        text = text.replace(': -> ', ': ')
    return text.removesuffix(' ->')
