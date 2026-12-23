from splin.operator import createTypeChecker
from splin.operator import traverse as walk
from splin.types import Asynchronous


def report(path):
    return f"Add missing 'async' to '{path.node.name.value}'"


def include():
    return ['FunctionDef']


def filter(path):
    if path.node.asynchronous:
        return False
    owners = []
    walk(path, {'Await': lambda found: owners.append(_is_owner(path, found))})
    return any(owners)


def fix(path):
    path.node.asynchronous = Asynchronous()


_is_scope = createTypeChecker(
    [
        '+: node -> FunctionDef',
        '+: node -> Lambda',
    ]
)


def _is_owner(function, found):
    return found.find_parent(_is_scope).node == function.node
