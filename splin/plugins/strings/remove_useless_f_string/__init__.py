from splin import template
from splin.operator import replace_with
from splin.operator import traverse as walk
from splin.types import type_of


def report():
    return "Remove 'f' of a string without values"


def include():
    return ['FormattedString']


def filter(path):
    whole = path
    while type_of(whole.parent.node) == 'ConcatenatedString':
        whole = whole.parent
    found = []
    walk(whole, {'FormattedStringExpression': found.append})
    return not found


def fix(path):
    node = path.node
    quote = node.end
    prefix = node.start[: -len(quote)].replace('f', '').replace('F', '')
    text = ''.join(part.value for part in node.parts).replace('{{', '{').replace('}}', '}')
    replace_with(path, template(f'{prefix}{quote}{text}{quote}'))
