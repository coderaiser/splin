import re

from splin import template
from splin.operator import replace_with
from splin.types import is_name, type_of

PLACE = re.compile(r'\{\{|\}\}|\{\}|\{|\}')


def report():
    return "Use an f-string instead of 'format()'"


def include():
    return ['Call']


def _is_value(node):
    if is_name(node):
        return True
    return type_of(node) == 'Attribute' and _is_value(node.value)


def filter(path):
    node = path.node
    func = node.func
    if type_of(func) != 'Attribute' or func.attr.value != 'format' or not node.args:
        return False
    text = func.value
    if type_of(text) != 'SimpleString' or text.prefix:
        return False
    if any(arg.star or arg.keyword or not _is_value(arg.value) for arg in node.args):
        return False
    places = PLACE.findall(text.raw_value)
    is_plain = '{' not in places and '}' not in places
    return is_plain and places.count('{}') == len(node.args)


def _dotted(node):
    return node.value if is_name(node) else f'{_dotted(node.value)}.{node.attr.value}'


def fix(path):
    node = path.node
    values = iter(_dotted(arg.value) for arg in node.args)
    text = node.func.value

    def place(found):
        return f'{{{next(values)}}}' if found[0] == '{}' else found[0]

    body = PLACE.sub(place, text.raw_value)
    replace_with(path, template(f'f{text.quote}{body}{text.quote}'))
