from splin import template
from splin.operator import is_type_exists, replace_with
from splin.plugins.type_checker._chain import instance_of, selector_of
from splin.types import (
    isBooleanOperation,
    isCall,
    isComparison,
    isEqual,
    isModule,
    isName,
    isOr,
    isReturn,
    isSimpleStatementLine,
    isSimpleString,
    isTuple,
    type_of,
)


def report(path):
    return f"Convert type check of '{path.node.name.value}' to type checker"


def fix(path):
    rules = ''.join(f'    {rule},\n' for rule in _rules_of(path.node))
    code = f'{path.node.name.value} = createTypeChecker([\n{rules}])'
    assignment = template(code, statement=True)
    assignment.leading_lines = path.node.leading_lines
    replace_with(path, assignment)


def traverse(*, push):
    def visit(path):
        if isModule(path.parent) and _rules_of(path.node):
            push(path)

    return {'FunctionDef': visit}


def _rules_of(node):
    params = node.params
    if node.decorators or node.asynchronous or len(params.params) != 1 or params.kwonly_params:
        return None
    line = node.body.body[0]
    if len(node.body.body) != 1 or not isSimpleStatementLine(line) or len(line.body) != 1:
        return None
    returned = line.body[0]
    if not isReturn(returned) or not returned.value:
        return None
    root = params.params[0].name.value
    checks = _types_of(returned.value, root)
    if not checks:
        return None
    return [_route(selector, name) for selector, name in checks]


def _route(selector, name):
    if not selector:
        return f"'+: -> {name}'"
    return f"'+: {selector} -> {name}'"


def _types_of(node, root):
    if isComparison(node):
        return _types_of_comparison(node, root)
    checks = []
    for part in _parts(node):
        found = _checks_of(part, root)
        if found is None:
            return None
        checks += found
    return checks


def _checks_of(node, root):
    found = instance_of(node, root)
    if found:
        selector, names = found
        return [(selector, name) for name in names]
    check = _type_of_call(node, root)
    return None if check is None else [check]


def _parts(node):
    if isBooleanOperation(node) and isOr(node.operator):
        return [*_parts(node.left), *_parts(node.right)]
    return [node]


def _type_of_call(node, root):
    if not isCall(node) or not isName(node.func) or len(node.args) != 1:
        return None
    name = node.func.value.removeprefix('is')
    selector = selector_of(node.args[0].value, root)
    if not node.func.value.startswith('is') or selector is None or not is_type_exists(name):
        return None
    return selector, name


def _types_of_comparison(node, root):
    left = node.left
    if len(node.comparisons) != 1 or not isCall(left) or len(left.args) != 1:
        return None
    if not isName(left.func) or left.func.value != 'type_of':
        return None
    selector = selector_of(left.args[0].value, root)
    target = node.comparisons[0]
    items = _items(target.comparator) if type_of(target.operator) == 'In' else None
    if isEqual(target.operator):
        items = [target.comparator]
    if selector is None or not items or not all(map(_is_type, items)):
        return None
    return [(selector, item.evaluated_value) for item in items]


def _items(node):
    return [element.value for element in node.elements] if isTuple(node) else None


def _is_type(node):
    return bool(isSimpleString(node)) and is_type_exists(node.evaluated_value)
