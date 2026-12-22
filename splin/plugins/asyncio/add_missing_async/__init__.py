from splin import template
from splin.operator import traverse as walk
from splin.types import type_of


def report(path):
    return f"Add missing 'async' to '{path.node.name.value}'"


def include():
    return ['FunctionDef']


def _is_scope(path):
    return type_of(path.node) in ('FunctionDef', 'Lambda')

def _is_owner(function, found):
    return found.find_parent(_is_scope).node == function.node


def filter(path):
    if path.node.asynchronous:
        return False
    owners = []
    walk(
        path, {
            'Await': lambda found: owners.append(_is_owner(path, found))
        }
    )
    return any(owners)


def fix(path):
    asynchronous = template('async def f():\n    pass', statement=True).asynchronous
    path.node.asynchronous = asynchronous
