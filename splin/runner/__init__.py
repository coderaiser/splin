import contextlib
import time
from contextvars import ContextVar

from splin import babel, loader, operator, traverser
from splin.runner._declarator import declarator_visitors
from splin.runner._includer import includer_visitors
from splin.runner._place import Place, Position
from splin.runner._replacer import replacer_visitors
from splin.runner._traverser import traverser_visitors

__all__ = ['Place', 'Position', 'run', 'timed']

_TIMES = ContextVar('times', default=None)


@contextlib.contextmanager
def timed(times):
    token = _TIMES.set(times)
    try:
        yield times
    finally:
        _TIMES.reset(token)


def _timed(function, name, times):
    def visit(path):
        started = time.perf_counter()
        function(path)
        times[name] = times.get(name, 0) + time.perf_counter() - started

    return visit


def _with_time(visitors, name, times):
    return {
        key: _timed(one, name, times)
        if callable(one)
        else {phase: _timed(function, name, times) for phase, function in one.items()}
        for key, one in visitors.items()
    }


def _visitor_maps(rules, places, fixers, fix, times):
    maps = []
    for rule in rules:
        start = len(maps)
        if rule.replace:
            maps += replacer_visitors(rule, places, fix)
        if rule.traverse:
            maps += traverser_visitors(rule, places, fixers, fix)
        if rule.include:
            maps += includer_visitors(rule, places, fixers, fix)
        if rule.declare:
            maps += declarator_visitors(rule, places, fixers, fix)
        if times is not None:
            maps[start:] = [_with_time(visitors, rule.name, times) for visitors in maps[start:]]
    return maps


def _check(source, rules, times=None):
    places, fixers = [], []
    root = babel.parse(source)
    maps = _visitor_maps(rules, places, fixers, False, times)
    babel.traverse(root, traverser.merge(maps))
    return places


def _fix_rule(source, rule, times):
    places, fixers = [], []
    root = babel.parse(source)
    maps = _visitor_maps([rule], places, fixers, True, times)
    babel.traverse(root, traverser.merge(maps))
    for fixer in fixers:
        fixer()
    return babel.generate(root)


def _fix_round(code, rules, times):
    pending = rules
    while pending:
        reported = {place.rule for place in _check(code, pending, times)}
        active = [rule for rule in pending if rule.name in reported]
        if not active:
            return code
        rule = active[0]
        code = _fix_rule(code, rule, times)
        pending = pending[pending.index(rule) + 1 :]
    return code


def _parser_place(error):
    message = operator.syntax_message(error)
    return Place('parser', message, Position(error.raw_line, error.raw_column))


def run(source, plugins, *, fix, fix_count, rules=None):
    times = _TIMES.get()
    try:
        babel.parse(source)
    except babel.ParseError as error:
        return source, [_parser_place(error)]
    loaded = [rule for rule in loader.load(plugins, rules) if rule.library in source]
    code = source
    places = _check(code, loaded, times)
    if fix and places:
        for _ in range(fix_count):
            fixed = _fix_round(code, loaded, times)
            if fixed == code:
                break
            code = fixed
        places = _check(code, loaded, times)
    return code, places
