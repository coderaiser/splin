from splin import babel, loader, traverser
from splin.runner._place import Place, Position
from splin.runner._replacer import visitor_maps

__all__ = ["Place", "Position", "run"]


def _pass(source, rules, fix):
    places = []
    root = babel.parse(source)
    babel.traverse(root, traverser.merge(visitor_maps(rules, places, fix)))
    return (babel.generate(root) if fix else source), places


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
