from splin.operator import createTypeChecker, replace_with_multiple


def report():
    return "Remove useless 'try'"


def include():
    return ['Try']


def fix(path):
    replace_with_multiple(path, list(path.node.body.body))


_is_raise = createTypeChecker(
    [
        ('-: body -> !IndentedBlock',),
        ('-: body.body.length', '!=', 1),
        ('-: body.body.0 -> !SimpleStatementLine',),
        ('-: body.body.0.body.length', '!=', 1),
        ('-: body.body.0.body.0 -> !Raise',),
        ('+: body.body.0.body.0.exc -> -',),
    ]
)


def _all_raise(handlers):
    return all(_is_raise(handler) for handler in handlers)


filter = createTypeChecker(
    [
        ('-: node.orelse -> +',),
        ('-: node.finalbody -> +',),
        ('-: node.body -> !IndentedBlock',),
        ('+: node.handlers', _all_raise),
    ]
)
