from splin.plugins.splin._returned_dict import returned_dict
from splin.plugins.splin._to_function import is_top_level

INCLUDE = 'def include():\n    __body'


def report():
    return "Use 'traverse' instead of 'include'"


def match():
    return {INCLUDE: _returns_dict}


def replace():
    return {INCLUDE: 'def traverse():\n    __body'}


def _returns_dict(_variables, path):
    return is_top_level(path) and returned_dict(path.node, 'include') is not None
