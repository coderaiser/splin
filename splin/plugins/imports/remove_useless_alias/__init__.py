from splin.operator import is_quoted, is_referenced, scope_of
from splin.types import isName


def report(path):
    return f"Remove useless alias of '{path.node.name.value}'"


def include():
    return ['ImportAlias']


def filter(path):
    name, asname = path.node.name, path.node.asname
    if not asname or not isName(name) or name.value != asname.name.value:
        return False
    scope = scope_of(path)
    return is_referenced(scope, name.value) or is_quoted(scope, name.value)


def fix(path):
    path.node.asname = None
