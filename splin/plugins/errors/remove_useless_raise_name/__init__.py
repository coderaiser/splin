from splin.operator import replace_with, references, scope_of
from splin import template
from splin.types import isName, type_of

OWNERS = ('ClassDef', 'ExceptHandler', 'ExceptStarHandler', 'FunctionDef', 'Lambda')


def report():
    return "Use 'raise' to raise the caught error again"


def include():
    return ['Raise']


def filter(path):
    node = path.node
    if node.cause or not node.exc or not isName(node.exc):
        return False
    owner = path.find_parent(lambda found: type_of(found.node) in OWNERS)
    if not owner or type_of(owner.node) != 'ExceptHandler' or not owner.node.name:
        return False
    name = owner.node.name.name.value
    if node.exc.value != name:
        return False
    binding = [use for use in references(scope_of(path), name) if use.node == node.exc]
    return bool(binding)


def fix(path):
    replace_with(path, template('raise', statement=True).body[0])
