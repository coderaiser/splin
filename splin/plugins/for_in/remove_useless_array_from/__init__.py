from splin.operator import traverse as walk
from splin.types import isName

FOR = 'for __a in list(__b):\n    __body'


def report():
    return "Avoid useless 'list()' in 'for'"


def match():
    return {FOR: _is_unused}


def replace():
    return {FOR: 'for __a in __b:\n    __body'}


def _is_unused(variables, path):
    items = variables['__b'].value
    if not isName(items):
        return False
    found = []
    walk(path.get('body'), {'Name': lambda use: found.append(use.node.value == items.value)})
    return not any(found)
