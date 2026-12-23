from splin.plugins.type_checker._dsl import checker_rules, traverse_checkers
from splin.types import isLambda, isTuple


def report():
    return 'Declare the function outside of createTypeChecker()'


def traverse(*, push):
    def visit(_path, array):
        for rule in checker_rules(array):
            for part in _parts(rule):
                if isLambda(part):
                    push(part)

    return traverse_checkers(visit)


def _parts(rule):
    if not isTuple(rule):
        return [rule]
    return [rule.get(f'elements.{index}.value') for index in range(len(rule.node.elements))]
