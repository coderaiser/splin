import re

import libcst as cst

from splin.babel._draft import Draft, unwrap
from splin.babel._table import Table

_MODULE = cst.Module(body=[])
_PLACEHOLDER = re.compile(r'(__[A-Za-z]\w*)')


def _code(node):
    if isinstance(node, list):
        return ', '.join(_code(item) for item in node)
    node = unwrap(node)
    if isinstance(node, cst.Arg):
        node = node.with_changes(comma=cst.MaybeSentinel.DEFAULT)
    return _MODULE.code_for_node(node)


def _parse(code, statement):
    if statement:
        return cst.parse_statement(code)
    try:
        return cst.parse_expression(code)
    except cst.ParserSyntaxError:
        return cst.parse_statement(code)


def template(text, variables=None, *, statement=False):
    variables = variables or {}

    def substitute(found):
        return _code(variables[found.group(1)])

    node = _parse(_PLACEHOLDER.sub(substitute, text), statement)
    return Draft(node, Table(None))
