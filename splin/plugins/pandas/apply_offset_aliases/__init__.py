import re

from splin import template
from splin.operator import createTypeChecker, replace_with
from splin.plugins._library import qualified

OLD = re.compile(r'(\d*)(M|Q|Y|BM|BQ|BY|SM|CBM)(-[A-Z]{3})?')


def report():
    return "Use 'ME', 'QE' and 'YE' offset aliases"


def include():
    return ['Arg']


def fix(path):
    text = path.node.value.value
    quote, alias = text[0], text[1:-1]
    new = OLD.sub(r'\1\2E\3', alias)
    replace_with(path.get('value'), template(f'{quote}{new}{quote}'))


def isOldAlias(path):
    return bool(OLD.fullmatch(path.node.value.evaluated_value))


def isNotDateRange(path):
    return qualified(path, path.parent.node.func) != 'pandas.date_range'


filter = createTypeChecker(
    [
        ('-: node.keyword.value', '!=', 'freq'),
        ('-: node.value -> !SimpleString',),
        ('-: parent.node -> !Call',),
        ('-', isNotDateRange),
        ('+', isOldAlias),
    ]
)
