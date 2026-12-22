from splin import template
from splin.plugins.returns._search import condition, is_search, replace_search


def report():
    return "Use 'any' instead of 'for'"


def include():
    return ['For']


def filter(path):
    return is_search(path, 'True', 'False')


def fix(path):
    loop = path.node
    variables = {'__a': condition(loop).test, '__b': loop.target, '__c': loop.iter}
    replace_search(path, template('any(__a for __b in __c)', variables))
