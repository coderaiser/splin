from splin import template
from splin.operator import extract, is_type_exists, replace_with
from splin.plugins.type_checker._chain import check_of, instance_of, is_negation, selector_of
from splin.types import (
    isComparison,
    isIf,
    isModule,
    isName,
    isReturn,
    isSimpleStatementLine,
    type_of,
)

_SIGNS = {
    'Equal': '=',
    'NotEqual': '!=',
    'GreaterThan': '>',
    'LessThan': '<',
    'GreaterThanEqual': '>=',
    'LessThanEqual': '<=',
}


_SHORTEST = 2


_LITERALS = ('Integer', 'Float', 'SimpleString')


def report(path):
    return f"Convert 'if' chain of '{path.node.name.value}' to type checker"


def fix(path):
    name = path.node.name.value
    rules = ''.join(f'    {rule},\n' for rule in _rules_of(path))
    code = f'{name} = createTypeChecker([\n{rules}])'
    assignment = template(code, statement=True)
    assignment.leading_lines = path.node.leading_lines
    replace_with(path, assignment)


def traverse(*, push):
    def visit(path):
        if isModule(path.parent) and _rules_of(path):
            push(path)

    return {'FunctionDef': visit}


def _rules_of(path):
    node = path.node
    params = node.params
    if node.decorators or node.asynchronous or len(params.params) != 1 or params.kwonly_params:
        return None
    if len(node.body.body) < _SHORTEST:
        return None
    root = params.params[0].name.value
    size = len(node.body.body)
    rules = [_branch(path.get(f'body.body.{index}'), root) for index in range(size - 1)]
    last = _returned(path.get(f'body.body.{size - 1}'))
    if last is None or None in rules:
        return None
    if isName(last.node) and last.node.value in ('True', 'False'):
        rules += ["'+'"] if last.node.value == 'True' else []
    else:
        rules.append(_rule('+', last, root))
    if None in rules or not any(rule.lstrip('(').startswith("'+") for rule in rules):
        return None
    return rules


def _returned(line):
    if isSimpleStatementLine(line):
        if len(line.node.body) != 1:
            return None
        line = line.get('body.0')
    if not isReturn(line) or not line.node.value:
        return None
    return line.get('value')


def _branch(statement, root):
    if not isIf(statement) or statement.node.orelse:
        return None
    body = statement.node.body
    if len(body.body) != 1:
        return None
    result = _returned(statement.get('body.body.0'))
    if result is None or not isName(result.node) or result.node.value not in ('True', 'False'):
        return None
    sign = '+' if result.node.value == 'True' else '-'
    return _rule(sign, statement.get('test'), root)


def _rule(sign, test, root):
    negation = is_negation(test)
    inner = test.get('expression') if negation else test
    selector = _length_of(inner.node, root)
    if selector is not None:
        return _text(sign, selector, '-' if negation else '+')
    instance = instance_of(inner.node, root)
    if instance and len(instance[1]) == 1:
        selector, names = instance
        return _text(sign, selector, f'{"!" if negation else ""}{names[0]}')
    found = check_of(test, root)
    if found:
        return _call_rule(sign, *found)
    return None if negation else _comparison_rule(sign, test.node, root)


def _text(sign, selector, target):
    if not selector:
        return f"'{sign}: -> {target}'"
    return f"'{sign}: {selector} -> {target}'"


def _call_rule(sign, selector, negation, name):
    mark = '!' if negation else ''
    kind = name.removeprefix('is')
    if name.startswith('is') and is_type_exists(kind):
        return _text(sign, selector, f'{mark}{kind}')
    command = ' '.join(part for part in (selector, '->', mark) if part)
    return f"('{sign}: {command}', {name})"


def _length_of(node, root):
    func = getattr(node, 'func', None)
    if func is not None and isName(func) and func.value == 'len' and len(node.args) == 1:
        selector = selector_of(node.args[0].value, root)
        return f'{selector}.length' if selector else None
    selector = selector_of(node, root)
    return selector or None


def _comparison_rule(sign, node, root):
    if not isComparison(node) or len(node.comparisons) != 1:
        return None
    target = node.comparisons[0]
    operation = _SIGNS.get(type_of(target.operator))
    literal = _literal(target.comparator)
    selector = _length_of(node.left, root)
    if not operation or literal is None or not selector:
        return None
    return f"('{sign}: {selector}', '{operation}', {literal})"


def _literal(node):
    if type_of(node) in _LITERALS:
        return repr(extract(node))
    if isName(node) and node.value in ('True', 'False', 'None'):
        return node.value
    return None
