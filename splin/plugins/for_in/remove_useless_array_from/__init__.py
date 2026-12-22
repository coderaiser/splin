from splin.operator import replace_with
from splin.operator import traverse as walk
from splin.types import is_name, type_of


def report():
    return "Avoid useless 'list()' in 'for'"


def include():
    return ['For']


def filter(path):
    call = path.node.iter
    if type_of(call) != 'Call' or not is_name(call.func) or call.func.value != 'list':
        return False
    if len(call.args) != 1 or not is_name(call.args[0].value):
        return False
    name = call.args[0].value.value
    found = []
    walk(path.get('body'), {'Name': lambda use: found.append(use.node.value == name)})
    return not any(found)


def fix(path):
    replace_with(path.get('iter'), path.node.iter.args[0].value)
