import inspect

from splin import operator
from splin.runner._place import Place, Position
from splin.runner._store import create_stores


def accepted(function, options):
    names = inspect.signature(function).parameters
    return {name: value for name, value in options.items() if name in names}


def message_of(rule, path):
    return rule.report(**accepted(rule.report, {'path': path, 'options': rule.options}))


def traverser_visitors(rule, places, fixers, fix):
    def push(path):
        places.append(Place(rule.name, message_of(rule, path), Position(**path.position)))
        if fix and rule.fix:
            fixers.append(lambda: rule.fix(path, **accepted(rule.fix, {'options': rule.options})))

    given = {'push': push, 'options': rule.options, **create_stores()}
    visitors = rule.traverse(**accepted(rule.traverse, given))
    return operator.bind(visitors)
