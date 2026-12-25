import re

from splin.operator import set_literal_value
from splin.plugins.type_checker._dsl import (
    checker_rules,
    is_tuple_of,
    parse_dsl,
    text_of,
    traverse_checkers,
)
from splin.types import isSimpleString, isTuple

_SHORTEST = 2


_SUCCESS = re.compile(r'^\+\s*:?\s*->\s*\+$')


_TARGET = re.compile(r'^-(.*->\s*)(!?)(\w+)$')


_BOOLEAN = re.compile(r'^-(.*->\s*)([+-])$')


_FLIP = {'+': '-', '-': '+'}


_INVERT = {'=': '!=', '!=': '=', '>': '<=', '<': '>=', '>=': '<', '<=': '>'}


def report(path):
    fail = checker_rules(path)[-2]
    return f"Remove useless success: invert '{text_of(_string_of(fail))}'"


def fix(path):
    fail = checker_rules(path)[-2]
    string = _string_of(fail)
    if is_tuple_of(fail, 3):
        sign = fail.get('elements.1.value')
        set_literal_value(sign, _INVERT[text_of(sign)])
    set_literal_value(string, _inverted(fail))
    elements = path.node.elements
    elements[-2].comma = elements[-1].comma
    path.node.elements = elements[:-1]


def traverse(*, push):
    def visit(_path, array):
        rules = checker_rules(array)
        if len(rules) < _SHORTEST or not _SUCCESS.match(text_of(_string_of(rules[-1])) or ''):
            return
        if _inverted(rules[-2]):
            push(array)

    return traverse_checkers(visit)


def _string_of(rule):
    if isTuple(rule) and rule.node.elements:
        return rule.get('elements.0.value')
    return rule


def _inverted(rule):
    text = text_of(_string_of(rule))
    if not text or not text.startswith('-'):
        return None
    if is_tuple_of(rule, 3):
        return f'+{text[1:]}' if text_of(rule.get('elements.1.value')) in _INVERT else None
    if is_tuple_of(rule, 2):
        return None if isSimpleString(rule.node.elements[1].value) else _inverted_function(text)
    return _inverted_target(text)


def _inverted_function(text):
    sign, selector, negation = parse_dsl(text) or ('', '', None)
    if not sign:
        return None
    if not selector:
        return '+: ->' if negation else '+: -> !'
    return f'+: {selector} ->' if negation else f'+: {selector} -> !'


def _inverted_target(text):
    found = _BOOLEAN.match(text)
    if found:
        return f'+{found[1]}{_FLIP[found[2]]}'
    found = _TARGET.match(text)
    if found:
        negation = '' if found[2] else '!'
        return f'+{found[1]}{negation}{found[3]}'
    return None
