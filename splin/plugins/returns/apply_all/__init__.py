from splin import template
from splin.plugins.returns._search import condition, is_search, replace_search
from splin.types import type_of


def report():
    return "Use 'all' instead of 'for'"


def include():
    return ['For']


def filter(path):
    return is_search(path, 'False', 'True')


def fix(path):
    loop = path.node
    test = condition(loop).test
    is_plain = type_of(test) in ('Name', 'Call', 'Attribute', 'Comparison')
    negated = 'not __a' if is_plain else 'not (__a)'
    variables = {'__a': test, '__b': loop.target, '__c': loop.iter}
    replace_search(path, template(f'all({negated} for __b in __c)', variables))
