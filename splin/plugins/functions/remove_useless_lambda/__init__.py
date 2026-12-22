from splin import template
from splin.operator import replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import isCall, isClassDef, isName

BUILTINS = ('abs', 'bool', 'bytes', 'float', 'int', 'len', 'repr', 'str')


def report(path):
    return f"Use '{path.node.body.func.value}' instead of 'lambda'"


def include():
    return ['Lambda']


def filter(path):
    """A builtin in a class does not get 'self', and a parameter can hide the builtin."""
    node = path.node
    call, params = node.body, node.params
    if not isCall(call) or not isName(call.func) or call.func.value not in BUILTINS:
        return False
    if len(params.params) != 1 or params.params[0].default or len(call.args) != 1:
        return False
    arg = call.args[0]
    name = params.params[0].name.value
    if arg.star or arg.keyword or not isName(arg.value) or arg.value.value != name:
        return False
    if isClassDef(scope_of(path).node):
        return False
    root = path.find(lambda found: not found.parent)
    shadowed = []
    func = call.func.value
    walk(root, {'Param': lambda use: shadowed.append(use.node.name.value == func)})
    return not any(shadowed)


def fix(path):
    replace_with(path, template(path.node.body.func.value))
