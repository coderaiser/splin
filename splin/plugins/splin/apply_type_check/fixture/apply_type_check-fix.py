from splin.types import type_of


def filter(path):
    if isImportStar(path.node):
        return False
    return not isDictComp(path.node.value) and isName(path.node)
