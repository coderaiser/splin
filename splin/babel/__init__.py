import libcst as cst
import libcst.matchers as m

from splin.babel._draft import Draft, unwrap
from splin.babel._path import NodePath
from splin.babel._pattern import match, root_name
from splin.babel._table import Apply, Table
from splin.babel._template import template

__all__ = [
    "ParseError",
    "generate",
    "is_call",
    "is_name",
    "match",
    "parse",
    "root_name",
    "template",
    "traverse",
]

ParseError = cst.ParserSyntaxError


def parse(source):
    module = cst.parse_module(source)
    return Draft(module, Table(module))


def traverse(root, visitors):
    table = root._table

    def visit(node):
        visitor = visitors.get(type(node).__name__)
        if visitor:
            visitor(NodePath(Draft(node, table)))
        for child in node.children:
            visit(child)

    visit(unwrap(root))


def generate(root):
    return unwrap(root).visit(Apply(root._table.changes)).code


def is_name(node, **fields):
    return m.matches(unwrap(node), m.Name(**fields))


def is_call(node, **fields):
    return m.matches(unwrap(node), m.Call(**fields))
