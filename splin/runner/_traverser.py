import inspect

from splin import operator
from splin.runner._place import Place, Position


def _accepted(function, options):
    names = inspect.signature(function).parameters
    return {name: value for name, value in options.items() if name in names}


def message_of(rule, path):
    return rule.report(**_accepted(rule.report, {'path': path, 'options': rule.options}))


def traverser_visitors(rule, places, fixers, fix):
    def push(path):
        places.append(Place(rule.name, message_of(rule, path), Position(**path.position)))
        if fix and rule.fix:
            fixers.append(lambda: rule.fix(path, **_accepted(rule.fix, {'options': rule.options})))

    visitors = rule.traverse(**_accepted(rule.traverse, {'push': push, 'options': rule.options}))
    return operator.bind(visitors)
