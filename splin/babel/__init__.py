import dataclasses
import functools

import libcst as cst

from splin.babel._draft import Draft, unwrap
from splin.babel._index import Parsed, index_of
from splin.babel._path import walk
from splin.babel._scope import get_binding, get_binding_path, rename
from splin.babel._table import Apply, Table
from splin.babel._template import template, template_code, variables_of
from splin.babel.types import (
    isAdd,
    isAddAssign,
    isAssign,
    isAttribute,
    isAugAssign,
    isAwait,
    isBinaryOperation,
    isBooleanOperation,
    isCall,
    isClassDef,
    isComparison,
    isDict,
    isDictComp,
    isDictElement,
    isElement,
    isElse,
    isEqual,
    isExpr,
    isFloat,
    isFunctionDef,
    isIf,
    isImport,
    isImportFrom,
    isImportStar,
    isIndentedBlock,
    isIndex,
    isInteger,
    isLambda,
    isLessThan,
    isList,
    isMatch,
    isMinus,
    isModule,
    isModulo,
    isName,
    isNot,
    isNotEqual,
    isOr,
    isParam,
    isRaise,
    isReturn,
    isSimpleStatementLine,
    isSimpleString,
    isSlice,
    isSubscript,
    isTrailingWhitespace,
    isTuple,
    isUnaryOperation,
    isWith,
)

__all__ = [
    'Asynchronous',
    'ParseError',
    'SimpleWhitespace',
    'generate',
    'get_binding',
    'get_binding_path',
    'isAdd',
    'isAddAssign',
    'isAssign',
    'isAttribute',
    'isAugAssign',
    'isAwait',
    'isBinaryOperation',
    'isBooleanOperation',
    'isCall',
    'isClassDef',
    'isComparison',
    'isDict',
    'isDictComp',
    'isDictElement',
    'isElement',
    'isElse',
    'isEqual',
    'isExpr',
    'isFloat',
    'isFunctionDef',
    'isIf',
    'isImport',
    'isImportFrom',
    'isImportStar',
    'isIndentedBlock',
    'isIndex',
    'isInteger',
    'isLambda',
    'isLessThan',
    'isList',
    'isMatch',
    'isMinus',
    'isModule',
    'isModulo',
    'isName',
    'isNot',
    'isNotEqual',
    'isOr',
    'isParam',
    'isRaise',
    'isReturn',
    'isSimpleStatementLine',
    'isSimpleString',
    'isSlice',
    'isSubscript',
    'isTrailingWhitespace',
    'isTuple',
    'isUnaryOperation',
    'isWith',
    'is_identical',
    'is_node',
    'is_node_type',
    'is_removed',
    'keep_layout',
    'keys',
    'lines_of',
    'parse',
    'parse_expression',
    'parse_statement',
    'rename',
    'table_of',
    'template',
    'template_code',
    'traverse',
    'type_of',
    'variables_of',
]

ParseError = cst.ParserSyntaxError


@functools.lru_cache(maxsize=4)
def _parsed(source):
    return Parsed(cst.parse_module(source))


def parse(source):
    parsed = _parsed(source)
    return Draft(parsed.module, Table(parsed.module, parsed))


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


def lines_of(suite):
    table = suite._table
    return [
        Draft(
            cst.SimpleStatementLine([small.with_changes(semicolon=cst.MaybeSentinel.DEFAULT)]),
            table,
        )
        for small in unwrap(suite).body
    ]


def keep_layout(node, new_node):
    old = unwrap(getattr(node, 'body', None))
    new = unwrap(getattr(new_node, 'body', None))
    if not isinstance(new, cst.IndentedBlock):
        return
    if isinstance(old, cst.IndentedBlock):
        new_node.body = new.with_changes(header=old.header)
        return
    if not isinstance(old, cst.SimpleStatementSuite):
        return
    if not all(isinstance(line, cst.SimpleStatementLine) for line in new.body):
        new_node.body = new.with_changes(header=old.trailing_whitespace)
        return
    small = [*line.body for line in new.body]
    new_node.body = old.with_changes(body=small)


def parse_expression(source):
    return Draft(cst.parse_expression(source), Table(None))


def parse_statement(source):
    return Draft(cst.parse_statement(source), Table(None))


def is_node(value):
    return isinstance(value, Draft)


def is_node_type(name):
    found = getattr(cst, name, None)
    is_class = isinstance(found, type) and issubclass(found, cst.CSTNode)
    return is_class and not name.startswith('Base')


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


def _split(visitors):
    enters, exits = {}, {}
    for name, visitor in visitors.items():
        if callable(visitor):
            enters[name] = visitor
            continue
        if 'enter' in visitor:
            enters[name] = visitor['enter']
        if 'exit' in visitor:
            exits[name] = visitor['exit']
    return enters, exits


def traverse(root, visitors):
    table = root._table
    enters, exits = _split(visitors)
    index = index_of(table)
    start = index.ids.get(id(unwrap(root))) if index else None
    if start is None:
        walk(table, root, enters, exits)
        return
    paths = {}
    for position, functions in index.events(start, enters, exits):
        path = index.path(table, start, position, paths)
        functions[type(index.nodes[position]).__name__](path)


def is_removed(node):
    return node._table.is_removed(unwrap(node))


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
