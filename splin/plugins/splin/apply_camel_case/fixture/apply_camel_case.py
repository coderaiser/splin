from splin import types
from splin.types import is_name, is_simple_statement_line as is_line, type_of
from splin.types import is_import_star


def filter(path):
    if is_import_star(path.node) or types.is_dict_comp(path.node):
        return False

    return is_name(path.node) or is_line(path.node) or type_of(path.node) == 'Call'
