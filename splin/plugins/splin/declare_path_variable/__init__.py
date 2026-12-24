from splin import template
from splin.operator import traverse as walk
from splin.types import isDictElement, isFunctionDef, isLambda


def report():
    return "Declare 'path' in the arguments"


def include():
    return ['Lambda']


def filter(path):
    node = path.node
    names = [param.name.value for param in node.params.params]
    if not isLambda(node) or len(names) != 1 or not _is_entry(path):
        return False
    found = []
    walk(path.get('body'), {'Name': lambda use: found.append(use.node.value)})
    return 'path' in found


def fix(path):
    params = path.node.params
    added = template('lambda a, path: 0').params.params
    params.params = [added[0].with_changes(name=params.params[0].name), added[1]]


def _is_entry(path):
    function = path.find(lambda found: isFunctionDef(found.node))
    is_table = bool(function) and function.node.name.value in ('match', 'replace')
    return is_table and isDictElement(path.parent.node)
