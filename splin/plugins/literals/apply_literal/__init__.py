from splin.operator import get_binding


def report(path):
    name = path.node.func.value
    return f"Use '{LITERALS[name]}' instead of '{name}()'"


LITERALS = {'dict': '{}', 'list': '[]', 'tuple': '()'}


def _is_builtin(name):
    return lambda _variables, path: not get_binding(path, name)


def match():
    return {f'{name}()': _is_builtin(name) for name in LITERALS}


def replace():
    return {f'{name}()': literal for name, literal in LITERALS.items()}
