from splin import template
from splin.operator import createTypeChecker, remove, replace_with, scope_of
from splin.types import isFunctionDef


def report():
    return 'Remove useless assignment of a variable to itself'


def include():
    return ['Assign']


def fix(path):
    block = path.parent.parent.node
    if len(block.body) > 1:
        remove(path)
        return
    replace_with(path, template('pass', statement=True).body[0])


def _is_other_value(path):
    return path.node.targets[0].target.value != path.node.value.value


def _is_param(path):
    scope = scope_of(path).node
    name = path.node.targets[0].target.value
    return isFunctionDef(scope) and any(param.name.value == name for param in scope.params.params)


filter = createTypeChecker(
    [
        ('-: node.targets.length', '!=', 1),
        ('-: parent.node.body.length', '!=', 1),
        ('-: node.targets.0.target -> !Name',),
        ('-: node.value -> !Name',),
        ('-', _is_other_value),
        ('+', _is_param),
    ]
)
