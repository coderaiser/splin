from splin.operator import replace_with
from splin.plugins.type_checker._dsl import checker_rules, text_of, traverse_checkers
from splin.types import isName, isSimpleString, isTuple

_COMPARED = (2, 3)


def report(path):
    return f"Remove useless tuple from: '{text_of(path.get('elements.0.value'))}'"


def fix(path):
    replace_with(path, path.node.elements[0].value)


def traverse(*, push):
    def visit(_path, array):
        rules = checker_rules(array)
        if _is_consistent(rules):
            return
        for rule in rules:
            if _is_useless(rule):
                push(rule)

    return traverse_checkers(visit)


def _is_consistent(rules):
    is_same = any(all(map(check, rules)) for check in (isSimpleString, isName))
    return is_same or any(map(_is_compared, rules))


def _is_compared(rule):
    return isTuple(rule) and len(rule.node.elements) in _COMPARED


def _is_useless(rule):
    if not isTuple(rule) or len(rule.node.elements) != 1:
        return False
    return ' -> ' in (text_of(rule.get('elements.0.value')) or '')
