from splin.operator import scope_of
from splin.operator import traverse as walk
from splin.types import isClassDef

BUILTINS = ('abs', 'bool', 'bytes', 'float', 'int', 'len', 'repr', 'str')


def report(path):
    return f"Use '{path.node.body.func.value}' instead of 'lambda'"


def match():
    return {f'lambda __x: {name}(__x)': _is_builtin for name in BUILTINS}


def replace():
    return {f'lambda __x: {name}(__x)': name for name in BUILTINS}


def _is_builtin(_variables, path):
    """A builtin in a class does not get 'self', and a parameter can hide the builtin."""
    if isClassDef(scope_of(path).node):
        return False
    root = path.scope.get_program_parent().path
    shadowed = []
    func = path.node.body.func.value
    walk(root, {'Param': lambda use: shadowed.append(use.node.name.value == func)})
    return not any(shadowed)
