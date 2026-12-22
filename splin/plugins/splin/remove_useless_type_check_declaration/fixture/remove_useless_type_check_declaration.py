def _is_name(node):
    return type_of(node) == 'Name'


def isCall(node):
    return isCall(node)


def filter(path):
    return _is_name(path.node) and isCall(path.node)
