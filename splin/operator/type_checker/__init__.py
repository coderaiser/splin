import inspect

from splin import babel
from splin.operator.type_checker._parsers import parse
from splin.operator.type_checker.instrument import instrument

__all__ = ['createTypeChecker', 'is_type_exists']


_SKIP = (None, False)


def createTypeChecker(rules, *, instrumentCoverage=instrument):
    checkers = parse(rules)

    def typeChecker(path, options=None):
        for index, checker in enumerate(checkers):
            if checker.matches(path, options):
                return index, checker.result
        return _SKIP

    wrapped = instrumentCoverage(rules, typeChecker)
    wrapped.__signature__ = inspect.signature(typeChecker)
    wrapped.is_type_checker = True
    return wrapped


def is_type_exists(name):
    return babel.is_node_type(name)
