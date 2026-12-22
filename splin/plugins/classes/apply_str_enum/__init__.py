from splin import template
from splin.operator import compare, insert_after
from splin.types import is_simple_statement_line, type_of

IMPORT = 'from enum import StrEnum'


def report():
    return "Use 'StrEnum' instead of 'str, Enum'"


def include():
    return ['ClassDef']


def _root(path):
    while path.parent:
        path = path.parent
    return path


def _imports_enum(line):
    """Is it 'from enum import Enum'?"""
    if not is_simple_statement_line(line):
        return False
    node = line.body[0]
    if type_of(node) != 'ImportFrom' or type_of(node.names) == 'ImportStar':
        return False
    names = [alias.name.value for alias in node.names if not alias.asname]
    return getattr(node.module, 'value', None) == 'enum' and 'Enum' in names


def _enum_import(root):
    lines = enumerate(root.node.body)
    return next((index for index, line in lines if _imports_enum(line)), None)


def filter(path):
    bases = path.node.bases
    names = [getattr(base.value, 'value', None) for base in bases]
    return names == ['str', 'Enum'] and _enum_import(_root(path)) is not None


def fix(path):
    node = path.node
    node.bases = template('class A(StrEnum):\n    pass', statement=True).bases
    root = _root(path)
    if not any(compare(line, IMPORT) for line in root.node.body):
        insert_after(root.get(f'body.{_enum_import(root)}'), template(IMPORT, statement=True))
