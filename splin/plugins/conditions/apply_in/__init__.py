from splin import template
from splin.operator import createTypeChecker, extract, is_simple, replace_with
from splin.types import isBooleanOperation, type_of


def report():
    return "Use 'in' instead of a chain of '=='"


def include():
    return ['BooleanOperation']


def fix(path):
    parts = _parts(path.node, 'Or')
    values = [part.comparisons[0].comparator for part in parts]
    variables = {'__a': parts[0].left, **{f'__v{i}': value for i, value in enumerate(values)}}
    items = ', '.join(f'__v{i}' for i in range(len(values)))
    replace_with(path, template(f'__a in ({items})', variables))


def _parts(node, operator):
    """'a', 'b' and 'c' of 'a or b or c'."""
    if isBooleanOperation(node) and type_of(node.operator) == operator:
        return [*_parts(node.left, operator), *_parts(node.right, operator)]
    return [node]


def _is_inner(path, operator):
    parent = path.parent.node
    return isBooleanOperation(parent) and type_of(parent.operator) == operator


isLiteral = createTypeChecker(
    [
        '+: -> Integer',
        '+: -> Float',
        '+: -> SimpleString',
    ]
)


isNamed = createTypeChecker(
    [
        ('+: -> Name',),
        ('-: -> !Attribute',),
        ('+', is_simple),
    ]
)


_is_equal = createTypeChecker(
    [
        ('-: -> !Comparison',),
        ('-: comparisons.length', '!=', 1),
        ('-: comparisons.0.operator -> !Equal',),
        ('-: comparisons.0.comparator -> !', isLiteral),
        ('+: left', isNamed),
    ]
)


def isInnerOr(path):
    return _is_inner(path, 'Or')


def comparesEqual(node):
    return all(_is_equal(part) for part in _parts(node, 'Or'))


def hasOneLeft(node):
    return len({extract(part.left) for part in _parts(node, 'Or')}) == 1


filter = createTypeChecker(
    [
        ('-: node.operator -> !Or',),
        ('-', isInnerOr),
        ('-: node -> !', comparesEqual),
        ('+: node', hasOneLeft),
    ]
)
