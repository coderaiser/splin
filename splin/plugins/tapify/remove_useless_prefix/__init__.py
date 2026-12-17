from dataclasses import dataclass

from splin import template
from splin.operator import replace_with
from splin.operator import traverse as _traverse
from splin.types import is_import, is_name, is_simple_statement_line

MODULE = 'tapify'


@dataclass
class Scan:
    index: int
    uses: list
    names: set
    has_collision: bool


def report():
    return f"Remove the useless '{MODULE}.' prefix"


def _is_import(statement):
    if not is_simple_statement_line(statement) or not is_import(statement.body[0]):
        return False
    names = statement.body[0].names
    return len(names) == 1 and is_name(names[0].name, value=MODULE) and names[0].asname is None


def _scan(module):
    imports = [i for i, statement in enumerate(module.node.body) if _is_import(statement)]
    if len(imports) != 1:
        return None
    uses, all_names = [], []
    _traverse(
        module,
        {
            f'{MODULE}.__a': uses.append,
            'Name': lambda path: all_names.append(path.node.value),
        },
    )
    names = {use.node.attr.value for use in uses}
    shown = [use.node.attr.value for use in uses]
    has_collision = any(all_names.count(name) > shown.count(name) for name in names)
    if not uses:
        return None
    return Scan(imports[0], uses, names, has_collision)


def traverse(*, push):
    def visit(module):
        scan = _scan(module)
        if scan and not scan.has_collision:
            push(module.get(f'body.{scan.index}'))

    return {'Module': visit}


def fix(path):
    scan = _scan(path.parent)
    for use in scan.uses:
        replace_with(use, template(use.node.attr.value))
    replace_with(path, template(f'from {MODULE} import {", ".join(sorted(scan.names))}'))
