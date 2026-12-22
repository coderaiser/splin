from splin.operator import compare_any
from splin.types import is_list, is_simple_string, is_tuple

SETTINGS = ('ADMINS', 'MANAGERS')
PAIR = 2


def report():
    return "Use email strings instead of tuples in 'ADMINS' and 'MANAGERS'"


def include():
    return ['Assign']


def _is_pair(element):
    value = element.value
    if not is_tuple(value) or len(value.elements) != PAIR:
        return False
    email = value.elements[1].value
    return is_simple_string(email) and '@' in email.value


def filter(path):
    node = path.node
    if not compare_any(node.targets[0].target, list(SETTINGS)) or not is_list(node.value):
        return False
    elements = node.value.elements
    return bool(elements) and all(map(_is_pair, elements))


def fix(path):
    for element in path.node.value.elements:
        element.value = element.value.elements[1].value
