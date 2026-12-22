from splin import template
from splin.operator import replace_with
from splin.plugins.strings.apply_f_string._parts import concat_parts, format_parts, percent_parts
from splin.types import is_binary_operation, is_call


def _found(path):
    node = path.node
    if is_call(node):
        return "'format()'", format_parts(node)
    if is_binary_operation(path.parent.node):
        return "'+'", None
    percent = percent_parts(path)
    if percent:
        return "'%'", percent
    return "'+'", concat_parts(node)


def report(path):
    return f'Use an f-string instead of {_found(path)[0]}'


def include():
    return ['Call', 'BinaryOperation']


def filter(path):
    return bool(_found(path)[1])


def fix(path):
    quote, body = _found(path)[1]
    replace_with(path, template(f'f{quote}{body}{quote}'))
