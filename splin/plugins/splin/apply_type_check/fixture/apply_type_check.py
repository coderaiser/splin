from splin.types import type_of


def filter(path):
    if type_of(path.node) == 'ImportStar':
        return False
    return type_of(path.node.value) != 'DictComp' and type_of(path.node) == 'Name'
