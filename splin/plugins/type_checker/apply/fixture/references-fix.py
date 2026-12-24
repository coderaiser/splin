from is_utils import is_imported


def is_hoisted(path):
    return True


is_any = createTypeChecker([
    ('-: node.computed', '=', True),
    ('+', is_imported),
    ('+', is_hoisted),
])
