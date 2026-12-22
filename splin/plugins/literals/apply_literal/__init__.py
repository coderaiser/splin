from splin import template
from splin.operator import get_binding, replace_with
from splin.types import is_name

LITERALS = {'dict': '{}', 'list': '[]', 'tuple': '()'}


def report(path):
    name = path.node.func.value
    return f"Use '{LITERALS[name]}' instead of '{name}()'"


def include():
    return ['Call']


def filter(path):
    node = path.node
    if node.args or not is_name(node.func) or node.func.value not in LITERALS:
        return False
    return not get_binding(path, node.func.value)


def fix(path):
    replace_with(path, template(LITERALS[path.node.func.value]))
