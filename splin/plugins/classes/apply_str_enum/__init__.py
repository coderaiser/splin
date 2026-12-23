from splin import template
from splin.operator import compare, createTypeChecker, insert_after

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


def _enum_import(root):
    lines = enumerate(root.node.body)
    return next((index for index, line in lines if _imports_enum(line)), None)


def _has_enum(names):
    return 'Enum' in [alias.name.value for alias in names if not alias.asname]


_imports_enum = createTypeChecker(
    [
        ('-: -> !SimpleStatementLine',),
        ('-: body.0 -> !ImportFrom',),
        ('-: body.0.names -> ImportStar',),
        ('-: body.0.module.value', '!=', 'enum'),
        ('+: body.0.names', _has_enum),
    ]
)
