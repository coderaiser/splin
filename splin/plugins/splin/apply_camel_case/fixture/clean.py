from splin.types import isName, type_of
from other import is_name as is_other


def is_dict(node):
    return isName(node) and node.is_dict()


def filter(path):
    return is_dict(path.node) or is_other(path.node) or path.node.value.isidentifier()
