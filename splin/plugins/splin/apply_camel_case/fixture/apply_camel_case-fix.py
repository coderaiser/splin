from splin import types
from splin.types import isName, isSimpleStatementLine as is_line, type_of
from splin.types import isImportStar


def filter(path):
    if isImportStar(path.node) or types.isDictComp(path.node):
        return False

    return isName(path.node) or is_line(path.node) or type_of(path.node) == 'Call'
