import operator

from splin import template
from splin.operator import extract, replace_with
from splin.types import type_of

OPERATORS = {
    'Equal': operator.eq,
    'NotEqual': operator.ne,
    'LessThan': operator.lt,
    'LessThanEqual': operator.le,
    'GreaterThan': operator.gt,
    'GreaterThanEqual': operator.ge,
}
KINDS = {'Integer': 'number', 'Float': 'number', 'SimpleString': 'string'}


def report():
    return 'Use a boolean instead of a comparison of literals'


def include():
    return ['Comparison']


def filter(path):
    node = path.node
    if len(node.comparisons) != 1:
        return False
    target = node.comparisons[0]
    kinds = {KINDS.get(type_of(node.left)), KINDS.get(type_of(target.comparator))}
    return len(kinds) == 1 and None not in kinds and type_of(target.operator) in OPERATORS


def fix(path):
    node = path.node
    target = node.comparisons[0]
    compute = OPERATORS[type_of(target.operator)]
    replace_with(path, template(str(compute(extract(node.left), extract(target.comparator)))))
