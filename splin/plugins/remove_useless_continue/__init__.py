import sys

from splin.operator import compare, remove

name = 'remove-useless-continue'


def report():
    return "Avoid useless 'continue'"


def traverse(*, push):
    def visit(loop):
        last = len(loop.node.body.body) - 1
        if compare(loop.node.body.body[last], 'continue'):
            push(loop.get(f'body.body.{last}'))

    return {'For': visit, 'While': visit}


def fix(path):
    remove(path)


rules = {
    'remove-useless-continue': sys.modules[__name__],
}
