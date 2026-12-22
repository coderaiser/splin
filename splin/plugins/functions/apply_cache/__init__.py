from splin import template
from splin.operator import replace_with
from splin.plugins._library import add_import, imported, qualified
from splin.types import isAttribute, isCall


def report():
    return "Use 'cache' instead of 'lru_cache(maxsize=None)'"


def include():
    return ['Decorator']


def filter(path):
    node = path.node.decorator
    if not isCall(node) or len(node.args) != 1:
        return False
    if qualified(path, node.func) != 'functools.lru_cache':
        return False
    arg = node.args[0]
    is_maxsize = not arg.keyword or arg.keyword.value == 'maxsize'
    is_free = imported(path).get('cache', 'functools.cache') == 'functools.cache'
    return is_maxsize and getattr(arg.value, 'value', None) == 'None' and is_free


def fix(path):
    func = path.node.decorator.func
    if isAttribute(func):
        replace_with(path.get('decorator'), template('__a.cache', {'__a': func.value}))
        return
    add_import(path.parent, 'functools', 'cache')
    replace_with(path.get('decorator'), template('cache'))
