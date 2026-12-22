import dataclasses
import functools
import importlib

import libcst as cst

from splin.babel._draft import Draft, unwrap
from splin.babel._index import index_of
from splin.babel._path import walk
from splin.babel._scope import get_binding, get_binding_path, rename
from splin.babel._table import Apply, Table
from splin.babel._template import template, variables_of

__all__ = [
    'Asynchronous',
    'ParseError',
    'SimpleWhitespace',
    'generate',
    'get_binding',
    'get_binding_path',
    'is_call',
    'is_class_def',
    'is_dict',
    'is_expr',
    'is_float',
    'is_function_def',
    'is_identical',
    'is_import',
    'is_indented_block',
    'is_integer',
    'is_lambda',
    'is_list',
    'is_name',
    'is_node',
    'is_simple_statement_line',
    'is_simple_string',
    'is_trailing_whitespace',
    'is_tuple',
    'is_with',
    'keys',
    'parse',
    'parse_expression',
    'parse_statement',
    'rename',
    'table_of',
    'template',
    'traverse',
    'type_of',
    'variables_of',
]

ParseError = cst.ParserSyntaxError


def parse(source):
    module = cst.parse_module(source)
    return Draft(module, Table(module))


_FORMAT_TYPES = (
    cst.MaybeSentinel,
    cst.Comma,
    cst.Dot,
    cst.AssignEqual,
    cst.BaseParenthesizableWhitespace,
)
_FORMAT_NAMES = (
    'lpar',
    'rpar',
    'leading_lines',
    'lines_after_decorators',
    'trailing_whitespace',
    'header',
    'footer',
    'indent',
)


def parse_expression(source):
    return Draft(cst.parse_expression(source), Table(None))


def parse_statement(source):
    return Draft(cst.parse_statement(source), Table(None))


def is_node(value):
    return isinstance(value, Draft)


def table_of(node):
    return node._table


def type_of(node):
    return type(unwrap(node)).__name__


def keys(node):
    node = unwrap(node)
    return [
        field.name
        for field in dataclasses.fields(node)
        if field.name not in _FORMAT_NAMES
        and not isinstance(getattr(node, field.name), _FORMAT_TYPES)
    ]


def traverse(root, visitors):
    table = root._table
    index = index_of(table)
    start = index.ids.get(id(unwrap(root))) if index else None
    if start is None:
        walk(table, root, visitors)
        return
    paths = {}
    for position in index.positions(start, visitors):
        path = index.path(table, start, position, paths)
        visitors[type(index.nodes[position]).__name__](path)


def is_identical(one, other):
    """The same code, with the same spaces and comments."""
    one, other = unwrap(one), unwrap(other)
    if isinstance(one, cst.CSTNode):
        return one.deep_equals(other)
    return one == other


def Asynchronous():
    return Draft(cst.Asynchronous(), Table(None))


def SimpleWhitespace(value=''):
    return Draft(cst.SimpleWhitespace(value), Table(None))


def generate(root):
    return unwrap(root).visit(Apply(root._table.changes)).code


@functools.cache
def _matchers():
    return importlib.import_module('libcst.matchers')


def _predicate(class_name):
    def predicate(node, **fields):
        matchers = _matchers()
        return matchers.matches(unwrap(node), getattr(matchers, class_name)(**fields))

    return predicate


is_call = _predicate('Call')
is_dict = _predicate('Dict')
is_expr = _predicate('Expr')
is_float = _predicate('Float')
is_import = _predicate('Import')
is_indented_block = _predicate('IndentedBlock')
is_integer = _predicate('Integer')
is_class_def = _predicate('ClassDef')
is_function_def = _predicate('FunctionDef')
is_lambda = _predicate('Lambda')
is_list = _predicate('List')
is_name = _predicate('Name')
is_simple_statement_line = _predicate('SimpleStatementLine')
is_simple_string = _predicate('SimpleString')
is_trailing_whitespace = _predicate('TrailingWhitespace')
is_tuple = _predicate('Tuple')
is_with = _predicate('With')
