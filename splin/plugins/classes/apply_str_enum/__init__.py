from splin import template
from splin.operator import compare, insert_after
from splin.types import isImportFrom, isImportStar, isSimpleStatementLine

IMPORT = 'from enum import StrEnum'


def report():
    return "Use 'StrEnum' instead of 'str, Enum'"


def include():
    return ['ClassDef']


def filter(path):
    bases = path.node.bases
    names = [getattr(base.value, 'value', None) for base in bases]
    return (
        names == ['str', 'Enum']
        and _enum_import(path.find(lambda found: not found.parent)) is not None
    )


def fix(path):
    node = path.node
    node.bases = template('class A(StrEnum):\n    pass', statement=True).bases
    root = path.find(lambda found: not found.parent)
    if not any(compare(line, IMPORT) for line in root.node.body):
        insert_after(root.get(f'body.{_enum_import(root)}'), template(IMPORT, statement=True))


def _imports_enum(line):
    """Is it 'from enum import Enum'?"""
    if not isSimpleStatementLine(line):
        return False
    node = line.body[0]
    if not isImportFrom(node) or isImportStar(node.names):
        return False
    names = [alias.name.value for alias in node.names if not alias.asname]
    return getattr(node.module, 'value', None) == 'enum' and 'Enum' in names


def _enum_import(root):
    lines = enumerate(root.node.body)
    return next((index for index, line in lines if _imports_enum(line)), None)
