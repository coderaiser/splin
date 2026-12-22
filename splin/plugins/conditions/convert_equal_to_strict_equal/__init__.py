from splin.types import is_not, type_of


def report():
    return "Use 'is' to compare with 'None'"


OPERATORS = {'==': 'is', '!=': 'is not'}


def _is_test(path):
    """Is only the truthiness of the value used?"""
    parent = path.parent
    kind = type_of(parent.node)
    if kind in ('If', 'While'):
        return parent.node.test == path.node
    if kind == 'UnaryOperation':
        return is_not(parent.node.operator)
    return kind == 'BooleanOperation' and _is_test(parent)


def match():
    return {f'__a {sign} None': lambda _variables, path: _is_test(path) for sign in OPERATORS}


def replace():
    return {f'__a {sign} None': f'__a {strict} None' for sign, strict in OPERATORS.items()}
