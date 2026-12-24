import re

from splin.types import isFunctionDef, isSimpleString


def report(path):
    name = path.node.key.evaluated_value
    return f"The declaration of '{name}' does not bind '{name}'"


def include():
    return ['DictElement']


def filter(path):
    key, value = path.node.key, path.node.value
    if not isSimpleString(key) or not isSimpleString(value) or not _is_declare(path):
        return False
    return not re.search(rf'\b{re.escape(key.evaluated_value)}\b', value.evaluated_value)


def _is_declare(path):
    function = path.find(lambda found: isFunctionDef(found.node))
    return bool(function) and function.node.name.value == 'declare'
