# keeps the leading comment
def is_one_import(path) -> bool:
    if not isImport(path.parent):
        return False

    return len(path.parent.node.names) == 1
