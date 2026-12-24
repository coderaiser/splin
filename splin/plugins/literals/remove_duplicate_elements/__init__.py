from splin.operator import remove
from splin.types import isElement, type_of

LITERALS = ('Integer', 'SimpleString', 'Float')


def report(path):
    return f'Duplicate element {path.node.value.value} in a set'


def include():
    return ['Element']


def filter(path):
    if type_of(path.parent.node) != 'Set' or _key(path.node) is None:
        return False
    elements = list(path.parent.node.elements)
    before = elements[: elements.index(path.node)]
    return _key(path.node) in [_key(item) for item in before]


def fix(path):
    remove(path)


def _key(element):
    if not isElement(element) or type_of(element.value) not in LITERALS:
        return None
    return element.value.value
