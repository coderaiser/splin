import re
from itertools import takewhile

from splin.types import isFunctionDef, isSimpleString

DEFINITION = re.compile(r'^(?:async def|def|class) (\w+)', re.MULTILINE)


def report(path):
    name = path.node.key.evaluated_value
    if not _is_bound(path):
        return f"The declaration of '{name}' does not bind '{name}'"
    return f"Identifier '{_repeated(path)}' has already been declared"


def include():
    return ['DictElement']


def filter(path):
    if not isSimpleString(path.node.key) or not _is_declare(path):
        return False
    return not _is_bound(path) or bool(_repeated(path))


def _is_bound(path):
    value = path.node.value
    if not isSimpleString(value):
        return True
    name = re.escape(path.node.key.evaluated_value)
    return bool(re.search(rf'\b{name}\b', value.evaluated_value))


def _is_declare(path):
    function = path.find(lambda found: isFunctionDef(found.node))
    return bool(function) and function.node.name.value == 'declare'


def _text(node):
    if isSimpleString(node):
        return node.evaluated_value
    parts = getattr(node, 'parts', None)
    if parts and len(parts) == 1:
        return getattr(parts[0], 'value', '')
    return ''


def _definitions(node):
    return DEFINITION.findall(_text(node))


def _repeated(path):
    earlier = takewhile(lambda element: element != path.node, path.parent.node.elements)
    before = [*_definitions_of(element) for element in earlier]
    return next((name for name in _definitions_of(path.node) if name in before), None)


def _definitions_of(element):
    return _definitions(getattr(element, 'value', None))
