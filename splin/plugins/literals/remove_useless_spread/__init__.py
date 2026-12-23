from splin import template
from splin.operator import createTypeChecker, get_binding, replace_with
from splin.types import type_of

USELESS = {
    'dict': ('Dict', 'DictComp'),
    'list': ('List', 'ListComp'),
    'set': ('List',),
    'tuple': ('Tuple',),
}


def report(path):
    return f"Remove useless '{path.node.func.value}()'"


def include():
    return ['Call']


def fix(path):
    value = path.node.args[0].value
    if path.node.func.value != 'set':
        replace_with(path, value)
        return
    variables = {f'__e{i}': element.value for i, element in enumerate(value.elements)}
    replace_with(path, template(f'{{{", ".join(variables)}}}', variables))


def _is_kept(node):
    name, value = node.func.value, node.args[0].value
    if type_of(value) not in USELESS[name]:
        return True
    return name == 'set' and not value.elements


def _is_builtin(path):
    return not get_binding(path, path.node.func.value)


filter = createTypeChecker(
    [
        ('-: node.func -> !Name',),
        ('-: node.func.value -> !', USELESS.__contains__),
        ('-: node.args.length', '!=', 1),
        ('-: node.args.0.star -> +',),
        ('-: node.args.0.keyword -> +',),
        ('-: node', _is_kept),
        ('+', _is_builtin),
    ]
)
