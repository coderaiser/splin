import inspect

from splin import operator
from splin.runner._place import Place, Position


def _accepted(function, options):
    names = inspect.signature(function).parameters
    return {name: value for name, value in options.items() if name in names}


def traverser_visitors(rule, places, fixers, fix):
    def push(path):
        places.append(Place(rule.name, rule.report(), Position(**path.position)))
        if fix:
            fixers.append(lambda: rule.fix(path))

    visitors = rule.traverse(**_accepted(rule.traverse, {"push": push}))
    return operator.bind(visitors)
