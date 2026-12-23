from splin.plugins.type_checker._dsl import traverse_checkers


def report():
    return 'A type checker with one route is useless, use a function'


def traverse(*, push):
    def visit(_path, array):
        if len(array.node.elements) == 1:
            push(array)

    return traverse_checkers(visit)
