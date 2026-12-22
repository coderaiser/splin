from splin import template
from splin.operator import traverse as walk
from splin.types import type_of


def report(path):
    return f"Add missing 'async' to '{path.node.name.value}'"


def include():
    return ['FunctionDef']


def _owner(path):
    path = path.parent
    while type_of(path.node) not in ('FunctionDef', 'Lambda'):
        path = path.parent
    return path


def filter(path):
    if path.node.asynchronous:
        return False
    owners = []
    walk(path, {'Await': lambda found: owners.append(_owner(found).node == path.node)})
    return any(owners)


def fix(path):
    path.node.asynchronous = template('async def f():\n    pass', statement=True).asynchronous
