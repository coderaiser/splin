import sys

from splin.operator import createTypeChecker, remove

name = 'remove-breakpoint'


def report():
    return "Avoid 'breakpoint()' call"


def include():
    return ['breakpoint()', 'pdb.set_trace()', 'ipdb.set_trace()']


filter = createTypeChecker(
    [
        '+: parent.node -> Expr',
    ]
)


def fix(path):
    remove(path.parent)


rules = {
    'remove-breakpoint': sys.modules[__name__],
}
