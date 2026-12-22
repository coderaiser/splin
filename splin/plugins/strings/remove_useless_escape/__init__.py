import re

from splin import template
from splin.operator import replace_with

ESCAPE = re.compile(r'\\(.)', re.DOTALL)
VALID = '\n\\\'"abfnrtv01234567x'


def report():
    return 'Remove useless escape'


def include():
    return ['SimpleString']


def filter(path):
    return _fixed(path.node) != path.node.value


def fix(path):
    replace_with(path, template(_fixed(path.node)))


def _fixed(node):
    """The same value without the escapes that do nothing or warn."""
    prefix, quote = node.prefix, node.quote
    if 'r' in prefix.lower() or len(quote) != 1:
        return node.value
    valid = VALID if 'b' in prefix.lower() else f'{VALID}NuU'
    other = {'"': "'", "'": '"'}[quote]

    def escape(found):
        char = found[1]
        if char == other:
            return char
        return found[0] if char in valid else f'\\{found[0]}'

    return f'{prefix}{quote}{ESCAPE.sub(escape, node.raw_value)}{quote}'
