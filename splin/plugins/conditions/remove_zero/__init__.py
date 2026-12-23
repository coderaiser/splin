from splin.operator import createTypeChecker, references, scope_of
from splin.operator import traverse as walk
from splin.types import isName, isNot, type_of

CONTAINERS = ('dict', 'frozenset', 'list', 'set', 'str', 'tuple')
DISPLAYS = ('Dict', 'DictComp', 'List', 'ListComp', 'Set', 'SetComp', 'SimpleString', 'Tuple')


def report():
    return "Use truthiness instead of 'len()' with zero"


def match():
    return {
        'len(__a) == 0': _is_known,
        'len(__a) != 0': _is_known_test,
        'len(__a) > 0': _is_known_test,
    }


def replace():
    return {
        'len(__a) == 0': 'not __a',
        'len(__a) != 0': '__a',
        'len(__a) > 0': '__a',
    }


def _is_test(path):
    """Is only the truthiness of the value used?"""
    parent = path.parent
    kind = type_of(parent.node)
    if kind in ('If', 'While'):
        return parent.node.test == path.node
    if kind == 'UnaryOperation':
        return isNot(parent.node.operator)
    return kind == 'BooleanOperation' and _is_test(parent)


_is_container = createTypeChecker(
    [
        ('+: -> Dict',),
        ('+: -> DictComp',),
        ('+: -> List',),
        ('+: -> ListComp',),
        ('+: -> Set',),
        ('+: -> SetComp',),
        ('+: -> SimpleString',),
        ('+: -> Tuple',),
        ('-: -> !Call',),
        ('-: func -> !Name',),
        ('+: func.value ->', CONTAINERS.__contains__),
    ]
)


def _is_variable(use):
    """Is it not 'x.name' or 'f(name=1)'?"""
    kind = type_of(use.parent.node)
    if kind == 'Attribute':
        return use.parent.node.attr != use.node
    return kind != 'Arg' or use.parent.node.keyword != use.node


def _kinds(path, name):
    """For every place that binds 'name': is it a container for sure?"""
    found = []

    def assign(use):
        for target in use.node.targets:
            if isName(target.target):
                if target.target.value == name:
                    found.append(_is_container(use.node.value))
                continue
            walk(
                use, {'Name': lambda item: found.append(False) if item.node.value == name else None}
            )

    def param(use):
        if use.node.name.value != name:
            return
        annotation = use.node.annotation
        kind = annotation.annotation if annotation else None
        found.append(bool(kind) and isName(kind) and kind.value in CONTAINERS)

    scope = scope_of(path)
    walk(scope, {'Assign': assign, 'Param': param})
    used = []
    walk(scope, {'Name': lambda use: used.append(use.node.value == name and _is_variable(use))})
    if sum(used) - len(references(scope, name)) != len(found):
        return []
    return found


def _is_known(variables, path):
    items = variables['__a'].value
    if not isName(items):
        return False
    kinds = _kinds(path, items.value)
    return bool(kinds) and all(kinds)


def _is_known_test(variables, path):
    return _is_test(path) and _is_known(variables, path)
