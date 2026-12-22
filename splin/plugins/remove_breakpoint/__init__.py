import sys

from splin.operator import remove
from splin.types import isExpr

name = 'remove-breakpoint'


def report():
    return "Avoid 'breakpoint()' call"


def include():
    return ['breakpoint()', 'pdb.set_trace()', 'ipdb.set_trace()']


def filter(path):
    return isExpr(path.parent.node)


def fix(path):
    remove(path.parent)


rules = {
    'remove-breakpoint': sys.modules[__name__],
}
