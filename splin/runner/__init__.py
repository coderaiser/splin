from splin import babel, loader, operator, traverser
from splin.runner._declarator import declarator_visitors
from splin.runner._includer import includer_visitors
from splin.runner._place import Place, Position
from splin.runner._replacer import replacer_visitors
from splin.runner._traverser import traverser_visitors

__all__ = ['Place', 'Position', 'run']


def _visitor_maps(rules, places, fixers, fix):
    maps = []
    for rule in rules:
        if rule.replace:
            maps += replacer_visitors(rule, places, fix)
        if rule.traverse:
            maps += traverser_visitors(rule, places, fixers, fix)
        if rule.include:
            maps += includer_visitors(rule, places, fixers, fix)
        if rule.declare:
            maps += declarator_visitors(rule, places, fixers, fix)
    return maps


def _check(source, rules):
    places, fixers = [], []
    root = babel.parse(source)
    babel.traverse(root, traverser.merge(_visitor_maps(rules, places, fixers, False)))
    return places


def _fix_rule(source, rule):
    places, fixers = [], []
    root = babel.parse(source)
    babel.traverse(root, traverser.merge(_visitor_maps([rule], places, fixers, True)))
    for fixer in fixers:
        fixer()
    return babel.generate(root)


def _fix_round(code, rules):
    pending = rules
    while pending:
        reported = {place.rule for place in _check(code, pending)}
        active = [rule for rule in pending if rule.name in reported]
        if not active:
            return code
        rule = active[0]
        code = _fix_rule(code, rule)
        pending = pending[pending.index(rule) + 1 :]
    return code


def _parser_place(error):
    message = operator.syntax_message(error)
    return Place('parser', message, Position(error.raw_line, error.raw_column))


def run(source, plugins, *, fix, fix_count, rules=None):
    try:
        babel.parse(source)
    except babel.ParseError as error:
        return source, [_parser_place(error)]
    loaded = [rule for rule in loader.load(plugins, rules) if rule.library in source]
    code = source
    places = _check(code, loaded)
    if fix and places:
        for _ in range(fix_count):
            fixed = _fix_round(code, loaded)
            if fixed == code:
                break
            code = fixed
        places = _check(code, loaded)
    return code, places
