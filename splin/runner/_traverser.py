import functools
import inspect

from splin import babel, operator
from splin.runner._place import Place, Position
from splin.runner._store import create_stores


@functools.lru_cache(maxsize=4096)
def _parameters(function):
    return frozenset(inspect.signature(function).parameters)


def accepted(function, options):
    names = _parameters(function)
    return {name: value for name, value in options.items() if name in names}


def message_of(rule, path):
    return rule.report(**accepted(rule.report, {'path': path, 'options': rule.options}))


def exclusions(rule):
    own = rule.exclude() if rule.exclude else []
    extra = rule.options.get('exclude', [])
    return [*own, *([extra] if isinstance(extra, str) else extra)]


def is_excluded(path, exclude):
    return any(
        babel.type_of(path.node) == key
        if babel.is_node_type(key)
        else operator.compare(path.node, key)
        for key in exclude
    )


def traverser_visitors(rule, places, fixers, fix):
    exclude = exclusions(rule)

    def push(path):
        if is_excluded(path, exclude):
            return
        places.append(Place(rule.name, message_of(rule, path), Position(**path.position)))
        if fix and rule.fix:
            fixers.append(lambda: rule.fix(path, **accepted(rule.fix, {'options': rule.options})))

    given = {'push': push, 'options': rule.options, **create_stores()}
    visitors = rule.traverse(**accepted(rule.traverse, given))
    return operator.bind(visitors)
