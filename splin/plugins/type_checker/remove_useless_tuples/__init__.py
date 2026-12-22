from splin.operator import replace_with
from splin.plugins.type_checker._dsl import checker_rules, text_of, traverse_checkers
from splin.types import isTuple


def report(path):
    return f"Remove useless tuple from: '{text_of(path.get('elements.0.value'))}'"


def fix(path):
    replace_with(path, path.node.elements[0].value)


def traverse(*, push):
    def visit(_path, array):
        for rule in checker_rules(array):
            if _is_useless(rule):
                push(rule)

    return traverse_checkers(visit)


def _is_useless(rule):
    if not isTuple(rule) or len(rule.node.elements) != 1:
        return False
    text = text_of(rule.get('elements.0.value'))
    return ' -> ' in (text or '')
