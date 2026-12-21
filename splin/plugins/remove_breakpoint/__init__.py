import sys

from splin.operator import remove
from splin.types import is_expr

name = 'remove-breakpoint'


def report():
    return "Avoid 'breakpoint()' call"


def include():
    return ['breakpoint()', 'pdb.set_trace()', 'ipdb.set_trace()']


def filter(path):
    return is_expr(path.parent.node)


def fix(path):
    remove(path.parent)


rules = {
    'remove-breakpoint': sys.modules[__name__],
}
