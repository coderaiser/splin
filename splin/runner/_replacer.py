from splin import babel, operator
from splin.operator.compare import get_template_values, root_name
from splin.runner._place import Place, Position
from splin.runner._traverser import accepted, message_of


def _apply(replacement, variables, path):
    if not callable(replacement):
        return operator.replace_with(path, babel.template(replacement, variables))
    result = replacement(variables, path)
    if isinstance(result, str):
        result = babel.template(result, variables)
    if babel.is_node(result):
        return operator.replace_with(path, result)
    return None


def replacer_visitors(rule, places, fix):
    given = {'options': rule.options}
    guards = rule.match(**accepted(rule.match, given))
    visitors = []
    for template, replacement in rule.replace(
        **accepted(rule.replace, {'options': rule.options})
    ).items():

        def visit(path, template=template, replacement=replacement):
            variables = get_template_values(path.node, template)
            if variables is None:
                return
            guard = guards.get(template)
            if guard and not guard(variables, path):
                return
            places.append(Place(rule.name, message_of(rule, path), Position(**path.position)))
            if fix:
                _apply(replacement, variables, path)

        visitors.append({root_name(template): visit})
    return visitors
