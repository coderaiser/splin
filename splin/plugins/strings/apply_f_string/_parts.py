import re

from splin.plugins.strings._string import is_string
from splin.types import (
    is_add,
    is_attribute,
    is_binary_operation,
    is_call,
    is_modulo,
    is_name,
    is_simple_string,
    is_tuple,
)

FIELD = re.compile(r'\{\{|\}\}|\{(\w*)\}|\{|\}')
PERCENT = re.compile(r'%%|%s|%|\{|\}')


def dotted(node):
    """'a.b' of a name or an attribute."""
    if is_name(node):
        return node.value
    if not is_attribute(node):
        return None
    value = dotted(node.value)
    return f'{value}.{node.attr.value}' if value else None


def _key(field, index):
    if not field:
        return index
    return int(field) if field.isdigit() else field


def format_parts(node):
    """The body of 'text.format()' as an f-string."""
    func = node.func
    if not is_attribute(func) or func.attr.value != 'format' or not node.args:
        return None
    text = func.value
    if not is_simple_string(text) or text.prefix or any(arg.star for arg in node.args):
        return None
    args = {}
    for index, arg in enumerate(node.args):
        args[arg.keyword.value if arg.keyword else index] = dotted(arg.value)
    fields = [found[1] for found in FIELD.finditer(text.raw_value) if found[0] not in ('{{', '}}')]
    if None in fields or None in args.values():
        return None
    if '' in fields and any(field.isdigit() for field in fields):
        return None
    keys = [_key(field, index) for index, field in enumerate(fields)]
    if set(keys) != set(args):
        return None
    values = iter(args[key] for key in keys)

    def place(found):
        return found[0] if found[0] in ('{{', '}}') else f'{{{next(values)}}}'

    return text.quote, FIELD.sub(place, text.raw_value)


def _operands(path, value):
    if is_tuple(value):
        return [dotted(element.value) for element in value.elements]
    if is_name(value) and is_string(path, value.value):
        return [value.value]
    return [None]


def percent_parts(path):
    """The body of 'text % values' as an f-string."""
    node = path.node
    text = node.left
    if not is_modulo(node.operator) or not is_simple_string(text) or text.prefix:
        return None
    marks = PERCENT.findall(text.raw_value)
    values = _operands(path, node.right)
    if '%' in marks or None in values or not values or marks.count('%s') != len(values):
        return None
    given = iter(values)
    plain = {'%%': '%', '{': '{{', '}': '}}'}

    def place(found):
        return plain.get(found[0]) or f'{{{next(given)}}}'

    return text.quote, PERCENT.sub(place, text.raw_value)


def _terms(node):
    if is_binary_operation(node) and is_add(node.operator):
        return [*_terms(node.left), *_terms(node.right)]
    return [node]


def _converted(node):
    """'x' of 'str(x)'."""
    if not is_call(node) or getattr(node.func, 'value', None) != 'str':
        return None
    if len(node.args) != 1 or node.args[0].star or node.args[0].keyword:
        return None
    return dotted(node.args[0].value)


def concat_parts(node):
    """The body of ''a' + str(x)' as an f-string."""
    if not is_add(node.operator):
        return None
    parts, quotes, names = [], set(), []
    for term in _terms(node):
        name = _converted(term)
        if name:
            names.append(name)
            parts.append(f'{{{name}}}')
        elif is_simple_string(term) and not term.prefix and len(term.quote) == 1:
            quotes.add(term.quote)
            parts.append(term.raw_value.replace('{', '{{').replace('}', '}}'))
        else:
            return None
    if len(quotes) != 1 or not names:
        return None
    return quotes.pop(), ''.join(parts)
