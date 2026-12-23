from splin import template
from splin.operator import createTypeChecker, replace_with
from splin.plugins._library import add_import, imported, qualified
from splin.types import isAttribute


def report():
    return "Use 'datetime.UTC' instead of 'timezone.utc'"


def include():
    return ['Attribute']


def fix(path):
    owner = path.node.value
    if isAttribute(owner):
        replace_with(path, template('__a.UTC', {'__a': owner.value}))
        return
    add_import(path, 'datetime', 'UTC')
    replace_with(path, template('UTC'))


def _is_not_utc(path):
    return qualified(path, path.node) != 'datetime.timezone.utc'


def _is_utc_free(path):
    return imported(path).get('UTC', 'datetime.UTC') == 'datetime.UTC'


filter = createTypeChecker(
    [
        ('-', _is_not_utc),
        ('+: node.value.value -> Name',),
        ('+', _is_utc_free),
    ]
)
