from splin.operator import compare_any, createTypeChecker
from splin.types import isList

SETTINGS = ('ADMINS', 'MANAGERS')
PAIR = 2


def report():
    return "Use email strings instead of tuples in 'ADMINS' and 'MANAGERS'"


def include():
    return ['Assign']


def filter(path):
    node = path.node
    if not compare_any(node.targets[0].target, list(SETTINGS)) or not isList(node.value):
        return False
    elements = node.value.elements
    return bool(elements) and all(map(isPair, elements))


def fix(path):
    for element in path.node.value.elements:
        element.value = element.value.elements[1].value


def isEmail(text):
    return '@' in text


isPair = createTypeChecker(
    [
        ('-: value -> !Tuple',),
        ('-: value.elements.length', '!=', PAIR),
        ('-: value.elements.1.value -> !SimpleString',),
        ('+: value.elements.1.value.value ->', isEmail),
    ]
)
