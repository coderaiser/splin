def filter(path):
    kind = type_of(path.node)
    if type_of(path.node) in ('Name', 'Call'):
        return kind == 'Name'
    if type_of(path.node) == kind:
        return False
    return type_of(path.node) != 'Unknown'


def fix(path):
    isTuple = type_of(path.node) == 'Tuple'
    return isTuple
