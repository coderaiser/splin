from splin.operator import createTypeChecker
from splin.types import isClassDef, isFunctionDef, type_of


def report():
    return "Use 'super()' without arguments"


def match():
    return {'super(__a, __b)': isOwn}


def replace():
    return {'super(__a, __b)': 'super()'}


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
    if not found or not isFunctionDef(found.node):
        return None
    holder = found.parent.parent
    if not holder or not isClassDef(holder.node):
        return None
    return found.node, holder.node


def hasSelf(_variables, path):
    found = _method(path)
    return bool(found) and bool(found[0].params.params)


def isOwnerInstance(variables, path):
    function, owner = _method(path)
    kind, instance = variables['__a'].value, variables['__b'].value
    return kind.value == owner.name.value and instance.value == function.params.params[0].name.value


isOwn = createTypeChecker(
    [
        ('-: __a.value -> !Name',),
        ('-: __b.value -> !Name',),
        ('-: -> !', hasSelf),
        ('+', isOwnerInstance),
    ]
)
