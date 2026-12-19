from splin.operator import compare
from splin.plugins.splin._to_function import is_top_level


def report():
    return "Use 'traverse' instead of 'replace' when using 'fix'"


def _is_fix(statement):
    name = getattr(statement, 'name', None)
    return getattr(name, 'value', None) == 'fix' or compare(statement, 'fix = __a')


def _has_fix(_variables, path):
    return is_top_level(path) and any(_is_fix(statement) for statement in path.parent.node.body)


def match():
    return {
        'def replace():\n    __body': _has_fix,
        'replace = __a': _has_fix,
    }


def replace():
    return {
        'def replace():\n    __body': 'def traverse():\n    __body',
        'replace = __a': 'traverse = __a',
    }
