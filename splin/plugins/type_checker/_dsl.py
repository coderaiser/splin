import re

from splin import template
from splin.operator import createTypeChecker, extract, replace_with
from splin.types import isSimpleString, isTuple

__all__ = [
    'checker_rules',
    'format_dsl',
    'is_tuple_of',
    'parse_dsl',
    'set_text',
    'text_of',
    'traverse_checkers',
    'traverse_dsl',
]


_DSL = re.compile(r'^([+-])(?::\s*(.*?))??\s*(?:->\s*(!?))?$')


_isCheckerCall = createTypeChecker(
    [
        ('-: node.func -> !Name',),
        ('-: node.func.value', '!=', 'createTypeChecker'),
        ('-: node.args.length', '=', 0),
        ('+: node.args.0.value -> List',),
    ]
)


def is_tuple_of(rule, size):
    return bool(isTuple(rule)) and len(rule.node.elements) == size


def traverse_checkers(visit):
    def on_call(path):
        if _isCheckerCall(path):
            visit(path, path.get('args.0.value'))

    return {'Call': on_call}


def checker_rules(array):
    return [array.get(f'elements.{index}.value') for index in range(len(array.node.elements))]


def _dsl_string(rule):
    if isTuple(rule) and rule.node.elements:
        rule = rule.get('elements.0.value')
    return rule if text_of(rule) is not None else None


def traverse_dsl(change, push):
    def visit(_path, array):
        for rule in checker_rules(array):
            string = _dsl_string(rule)
            if string and change(text_of(string)) not in (None, text_of(string)):
                push(string)

    return traverse_checkers(visit)


def text_of(path):
    if not isSimpleString(path):
        return None
    raw = path.node.value
    text = extract(path.node)
    return text if isinstance(text, str) and raw[1:-1] == text else None


def set_text(path, text):
    quote = path.node.value[0]
    replace_with(path, template(f'{quote}{text}{quote}'))


def parse_dsl(text):
    found = _DSL.match(text)
    if not found:
        return None
    sign, selector, negation = found.groups()
    return sign, selector or '', negation


def format_dsl(sign, selector, target):
    if not selector:
        return f'{sign}: -> {target}'
    return f'{sign}: {selector} -> {target}'
