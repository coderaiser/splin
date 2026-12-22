from splin.types import is_class_def, is_function_def, is_name, type_of


def report():
    return "Use 'super()' without arguments"


def _method(path):
    """The function of the call and the class of the function."""
    scopes = (
        'ClassDef',
        'FunctionDef',
        'Lambda',
        'ListComp',
        'SetComp',
        'DictComp',
        'GeneratorExp',
    )
    found = path.find_parent(lambda parent: type_of(parent.node) in scopes)
    if not found or not is_function_def(found.node):
        return None
    holder = found.parent.parent
    if not holder or not is_class_def(holder.node):
        return None
    return found.node, holder.node


def _is_own(variables, path):
    found = _method(path)
    if not found:
        return False
    function, owner = found
    params = function.params.params
    kind, instance = variables['__a'].value, variables['__b'].value
    if not params or not is_name(kind) or not is_name(instance):
        return False
    return kind.value == owner.name.value and instance.value == params[0].name.value


def match():
    return {'super(__a, __b)': _is_own}


def replace():
    return {'super(__a, __b)': 'super()'}
