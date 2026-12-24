from splin import template
from splin.operator import replace_with

LONG = 5


def report():
    return "Use '_' as a numeric separator"


def include():
    return ['Integer']


def filter(path):
    value = path.node.value
    return value.isdigit() and len(value) >= LONG and not value.startswith('0')


def fix(path):
    replace_with(path, template(f'{int(path.node.value):_}'))
