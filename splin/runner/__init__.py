from splin import babel, loader, traverser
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


def _pass(source, rules, fix):
    if not fix:
        return source, _check(source, rules)
    code = source
    for rule in rules:
        code = _fix_rule(code, rule)
    return code, []


def run(source, plugins, *, fix, fix_count):
    rules = loader.load(plugins)
    code = source
    if fix:
        for _ in range(fix_count):
            fixed, _ = _pass(code, rules, True)
            if fixed == code:
                break
            code = fixed
    return code, _pass(code, rules, False)[1]
