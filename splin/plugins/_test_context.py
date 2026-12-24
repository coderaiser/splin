from splin.types import isNot, type_of


def is_test(path):
    parent = path.parent
    kind = type_of(parent.node)
    if kind in ('If', 'While', 'IfExp'):
        return parent.node.test == path.node
    if kind == 'UnaryOperation':
        return isNot(parent.node.operator)
    return kind == 'BooleanOperation' and is_test(parent)
