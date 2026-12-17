import libcst as cst
import libcst.matchers as m

from splin.babel._draft import Draft, unwrap
from splin.babel._path import NodePath
from splin.babel._pattern import get_template_values, root_name
from splin.babel._table import Apply, Table
from splin.babel._template import template

__all__ = [
    "ParseError",
    "generate",
    "get_template_values",
    "is_call",
    "is_dict",
    "is_expr",
    "is_float",
    "is_import",
    "is_indented_block",
    "is_integer",
    "is_list",
    "is_name",
    "is_simple_statement_line",
    "is_simple_string",
    "is_trailing_whitespace",
    "is_tuple",
    "parse",
    "root_name",
    "simple_whitespace",
    "template",
    "traverse",
]

ParseError = cst.ParserSyntaxError


def parse(source):
    module = cst.parse_module(source)
    return Draft(module, Table(module))


def traverse(root, visitors):
    table = root._table

    def visit(node, parent):
        path = NodePath(Draft(node, table), parent)
        visitor = visitors.get(type(node).__name__)
        if visitor:
            visitor(path)
        for child in node.children:
            visit(child, path)

    visit(unwrap(root), None)


def simple_whitespace(value=""):
    return Draft(cst.SimpleWhitespace(value), Table(None))


def generate(root):
    return unwrap(root).visit(Apply(root._table.changes)).code


def _predicate(class_name):
    matcher = getattr(m, class_name)

    def predicate(node, **fields):
        return m.matches(unwrap(node), matcher(**fields))

    return predicate


is_call = _predicate("Call")
is_dict = _predicate("Dict")
is_expr = _predicate("Expr")
is_float = _predicate("Float")
is_import = _predicate("Import")
is_indented_block = _predicate("IndentedBlock")
is_integer = _predicate("Integer")
is_list = _predicate("List")
is_name = _predicate("Name")
is_simple_statement_line = _predicate("SimpleStatementLine")
is_simple_string = _predicate("SimpleString")
is_trailing_whitespace = _predicate("TrailingWhitespace")
is_tuple = _predicate("Tuple")
