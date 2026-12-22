from splin.types import is_name, type_of

ARGUMENTS = 2


def report():
    return "Use 'super()' without arguments"


def include():
    return ['Call']


def _method(path):
    """The function of the call and the class of the function."""
    path = path.parent
    kinds = ('ClassDef', 'FunctionDef', 'Lambda', 'ListComp', 'SetComp', 'DictComp', 'GeneratorExp')
    while path.parent and type_of(path.node) not in kinds:
        path = path.parent
    if type_of(path.node) != 'FunctionDef':
        return None
    holder = path.parent.parent
    if not holder or type_of(holder.node) != 'ClassDef':
        return None
    return path.node, holder.node


def filter(path):
    node = path.node
    if not is_name(node.func) or node.func.value != 'super' or len(node.args) != ARGUMENTS:
        return False
    found = _method(path)
    if not found:
        return False
    function, owner = found
    params = function.params.params
    kind, instance = (arg.value for arg in node.args)
    if not params or not is_name(kind) or not is_name(instance):
        return False
    return kind.value == owner.name.value and instance.value == params[0].name.value


def fix(path):
    path.node.args = []
