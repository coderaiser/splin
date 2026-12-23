from splin import template
from splin.operator import createTypeChecker, references, replace_with, scope_of
from splin.types import type_of

OWNERS = ('ClassDef', 'ExceptHandler', 'ExceptStarHandler', 'FunctionDef', 'Lambda')


def report():
    return "Use 'raise' to raise the caught error again"


def include():
    return ['Raise']


def isCaughtName(path):
    owner = path.find_parent(lambda found: type_of(found.node) in OWNERS)
    if not owner or type_of(owner.node) != 'ExceptHandler' or not owner.node.name:
        return False
    name = owner.node.name.name.value
    if path.node.exc.value != name:
        return False
    return any(use.node == path.node.exc for use in references(scope_of(path), name))


filter = createTypeChecker(
    [
        ('-: node.cause -> +',),
        ('-: node.exc -> !Name',),
        ('+', isCaughtName),
    ]
)


def fix(path):
    replace_with(path, template('raise', statement=True).body[0])
