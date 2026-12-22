from splin.operator import remove
from splin.types import is_dict_element, is_float, is_integer, is_name, is_simple_string


def _is_literal(node):
    return is_integer(node) or is_float(node) or is_simple_string(node)


def _key(element):
    if not is_dict_element(element) or not _is_literal(element.key):
        return None
    return element.key.value


def _overwritten(node):
    """The positions of the elements that a later key replaces."""
    keys = [_key(element) for element in node.elements]
    found = []
    for index, key in enumerate(keys):
        value = getattr(node.elements[index], 'value', None)
        is_quiet = value is not None and (_is_literal(value) or is_name(value))
        if key is not None and is_quiet and key in keys[index + 1 :]:
            found.append(index)
    return found


def report(path):
    element = path.node.elements[_overwritten(path.node)[0]]
    return f'Remove duplicate key {element.key.value}'


def include():
    return ['Dict']


def filter(path):
    return bool(_overwritten(path.node))


def fix(path):
    for index in _overwritten(path.node):
        remove(path.get(f'elements.{index}'))
