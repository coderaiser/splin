from splin import babel, compare, operator
from splin.runner._place import Place, Position


def _visitors(rule, places, fix):
    guards = rule.match()
    visitors = []
    for template, replacement in rule.replace().items():

        def visit(path, template=template, replacement=replacement):
            variables = compare.match(template, path.node)
            if variables is None:
                return
            guard = guards.get(template)
            if guard and not guard(variables, path):
                return
            places.append(Place(rule.name, rule.report(), Position(**path.position)))
            if fix:
                operator.replace_with(path, babel.template(replacement, variables))

        visitors.append({compare.root_name(template): visit})
    return visitors


def visitor_maps(rules, places, fix):
    return [visitors for rule in rules for visitors in _visitors(rule, places, fix)]
