from is_utils import is_imported


def is_hoisted(path):
    return True


def is_any(path):
    if path.node.computed == True:
        return False

    return is_imported(path) or is_hoisted(path)
