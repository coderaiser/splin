from splin.operator import scope_of
from splin.operator import traverse as walk
from splin.types import isName, type_of

OPERATORS = ('+', '-', '*', '/', '//', '%', '**', '|', '&', '^')
NUMBERS = ('Integer', 'Float')


def report():
    return 'Use an augmented assignment'


def match():
    return {f'__a = __a {operator} __b': _is_plain for operator in OPERATORS}


def replace():
    return {f'__a = __a {operator} __b': f'__a {operator}= __b' for operator in OPERATORS}


def _is_plain(variables, path):
    name, value = variables['__a'], variables['__b']
    if type_of(name) != 'AssignTarget' and not isName(name):
        return False
    kind = type_of(value)
    if kind not in (*NUMBERS, 'SimpleString'):
        return False
    return _is_immutable(path, name.value)


def _is_immutable(path, name):
    found = []

    def assign(use):
        targets = [target.target for target in use.node.targets]
        if any(isName(target) and target.value == name for target in targets):
            found.append(type_of(use.node.value) in (*NUMBERS, 'SimpleString'))

    walk(scope_of(path), {'Assign': assign})
    return any(found)
