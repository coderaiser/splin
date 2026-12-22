from splin.types import type_of


def filter(path):
    if is_import_star(path.node):
        return False
    return not is_dict_comp(path.node.value) and is_name(path.node)
