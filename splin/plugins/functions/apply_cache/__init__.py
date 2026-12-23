from splin import template
from splin.operator import createTypeChecker, replace_with
from splin.plugins._library import add_import, imported, qualified
from splin.types import isAttribute


def report():
    return "Use 'cache' instead of 'lru_cache(maxsize=None)'"


def include():
    return ['Decorator']


def fix(path):
    func = path.node.decorator.func
    if isAttribute(func):
        replace_with(path.get('decorator'), template('__a.cache', {'__a': func.value}))
        return
    add_import(path.parent, 'functools', 'cache')
    replace_with(path.get('decorator'), template('cache'))


def _is_not_lru_cache(path):
    return qualified(path, path.node.decorator.func) != 'functools.lru_cache'


def _is_other_keyword(arg):
    return bool(arg.keyword) and arg.keyword.value != 'maxsize'


def _is_cache_free(path):
    return imported(path).get('cache', 'functools.cache') == 'functools.cache'


filter = createTypeChecker(
    [
        ('-: node.decorator -> !Call',),
        ('-: node.decorator.args.length', '!=', 1),
        ('-', _is_not_lru_cache),
        ('-: node.decorator.args.0', _is_other_keyword),
        ('-: node.decorator.args.0.value.value', '!=', 'None'),
        ('+', _is_cache_free),
    ]
)
