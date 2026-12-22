from splin import template
from splin.operator import remove, replace_with, scope_of
from splin.types import is_function_def, is_name


def report():
    return 'Remove useless assignment of a variable to itself'


def include():
    return ['Assign']


def filter(path):
    node = path.node
    target = node.targets[0].target
    if len(node.targets) != 1 or len(path.parent.node.body) != 1:
        return False
    if not is_name(target) or not is_name(node.value) or target.value != node.value.value:
        return False
    scope = scope_of(path).node
    return is_function_def(scope) and any(
        param.name.value == target.value for param in scope.params.params
    )


def fix(path):
    block = path.parent.parent.node
    if len(block.body) > 1:
        remove(path)
        return
    replace_with(path, template('pass', statement=True).body[0])
