import functools
import importlib

from splin.babel._draft import unwrap

__all__ = [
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
]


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
