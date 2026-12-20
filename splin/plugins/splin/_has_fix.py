from splin.operator import compare
from splin.plugins.splin._to_function import is_top_level


def _is_fix(statement):
    name = getattr(statement, 'name', None)
    return getattr(name, 'value', None) == 'fix' or compare(statement, 'fix = __a')


def has_fix(path):
    return is_top_level(path) and any(_is_fix(statement) for statement in path.parent.node.body)
