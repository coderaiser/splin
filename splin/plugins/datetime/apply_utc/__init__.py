from splin import template
from splin.operator import replace_with
from splin.plugins._library import add_import, imported, qualified
from splin.types import isAttribute, isName


def report():
    return "Use 'datetime.UTC' instead of 'timezone.utc'"


def include():
    return ['Attribute']


def filter(path):
    if qualified(path, path.node) != 'datetime.timezone.utc':
        return False
    if isAttribute(path.node.value) and isName(path.node.value.value):
        return True
    return imported(path).get('UTC', 'datetime.UTC') == 'datetime.UTC'


def fix(path):
    owner = path.node.value
    if isAttribute(owner):
        replace_with(path, template('__a.UTC', {'__a': owner.value}))
        return
    add_import(path, 'datetime', 'UTC')
    replace_with(path, template('UTC'))
