from splin.operator import is_quoted, remove
from splin.operator import traverse as walk
from splin.types import isClassDef


def report(path):
    return f"Private method '{path.node.name.value}' is never used"


def include():
    return ['FunctionDef']


def filter(path):
    name = path.node.name.value
    if not name.startswith('__') or name.endswith('__') or path.node.decorators:
        return False
    owner = path.parent.parent
    if not owner or not isClassDef(owner.node):
        return False
    found = []
    walk(owner, {'Attribute': lambda use: found.append(use.node.attr.value)})
    walk(owner, {'Name': lambda use: found.append(use.node.value)})
    return found.count(name) == 1 and not is_quoted(owner, name)


def fix(path):
    remove(path)
