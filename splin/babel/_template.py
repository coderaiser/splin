import libcst as cst

from splin.babel._draft import Draft, unwrap
from splin.babel._pattern import _PLACEHOLDER
from splin.babel._table import Table

_MODULE = cst.Module(body=[])


def _code(node):
    node = unwrap(node)
    if isinstance(node, cst.Arg):
        node = node.with_changes(comma=cst.MaybeSentinel.DEFAULT)
    return _MODULE.code_for_node(node)


def template(text, variables=None):
    variables = variables or {}

    def substitute(found):
        return _code(variables[found.group(1)])

    node = cst.parse_expression(_PLACEHOLDER.sub(substitute, text))
    return Draft(node, Table(None))
