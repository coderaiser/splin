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
        return matchers.matches(
            unwrap(getattr(node, 'node', node)), getattr(matchers, class_name)(**fields)
        )

    predicate.__name__ = f'is{class_name}'
    return predicate


isCall = _predicate('Call')
isAdd = _predicate('Add')
isAddAssign = _predicate('AddAssign')
isAssign = _predicate('Assign')
isAttribute = _predicate('Attribute')
isAugAssign = _predicate('AugAssign')
isAwait = _predicate('Await')
isBinaryOperation = _predicate('BinaryOperation')
isBooleanOperation = _predicate('BooleanOperation')
isComparison = _predicate('Comparison')
isDictComp = _predicate('DictComp')
isDictElement = _predicate('DictElement')
isElement = _predicate('Element')
isElse = _predicate('Else')
isEqual = _predicate('Equal')
isIf = _predicate('If')
isImportFrom = _predicate('ImportFrom')
isImportStar = _predicate('ImportStar')
isIndex = _predicate('Index')
isLessThan = _predicate('LessThan')
isMatch = _predicate('Match')
isMinus = _predicate('Minus')
isModule = _predicate('Module')
isModulo = _predicate('Modulo')
isNot = _predicate('Not')
isNotEqual = _predicate('NotEqual')
isOr = _predicate('Or')
isParam = _predicate('Param')
isRaise = _predicate('Raise')
isReturn = _predicate('Return')
isSlice = _predicate('Slice')
isSubscript = _predicate('Subscript')
isUnaryOperation = _predicate('UnaryOperation')
isDict = _predicate('Dict')
isExpr = _predicate('Expr')
isFloat = _predicate('Float')
isImport = _predicate('Import')
isIndentedBlock = _predicate('IndentedBlock')
isInteger = _predicate('Integer')
isClassDef = _predicate('ClassDef')
isFunctionDef = _predicate('FunctionDef')
isLambda = _predicate('Lambda')
isList = _predicate('List')
isName = _predicate('Name')
isSimpleStatementLine = _predicate('SimpleStatementLine')
isSimpleString = _predicate('SimpleString')
isTrailingWhitespace = _predicate('TrailingWhitespace')
isTuple = _predicate('Tuple')
isWith = _predicate('With')
