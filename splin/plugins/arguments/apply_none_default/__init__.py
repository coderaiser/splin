from splin import template
from splin.types import (
    is_expr,
    is_indented_block,
    is_name,
    is_simple_statement_line,
    is_simple_string,
    type_of,
)

EMPTY = ('[]', '{}', 'set()', 'list()', 'dict()')
CACHES = ('cache', 'memo')


def _empty(node):
    """The code of a new empty container."""
    kind = type_of(node)
    if kind in ('List', 'Dict') and not node.elements:
        return '[]' if kind == 'List' else '{}'
    if kind != 'Call' or node.args or not is_name(node.func):
        return None
    text = f'{node.func.value}()'
    return text if text in EMPTY else None


def _is_shared(param):
    name = param.name.value
    default = param.default
    return bool(default) and bool(_empty(default)) and not any(word in name for word in CACHES)


def _params(node):
    params = node.params
    return [*params.posonly_params, *params.params, *params.kwonly_params]


def _names(node):
    return [param.name.value for param in _params(node) if _is_shared(param)]


def report(path):
    return f"Use 'None' as the default of '{', '.join(_names(path.node))}'"


def include():
    return ['FunctionDef']


def filter(path):
    return is_indented_block(path.node.body) and bool(_names(path.node))


def _is_docstring(statement):
    if not is_simple_statement_line(statement):
        return False
    small = statement.body[0]
    return is_expr(small) and is_simple_string(small.value)


def fix(path):
    node = path.node
    checks = []
    for param in _params(node):
        if not _is_shared(param):
            continue
        text = f'if {param.name.value} is None:\n    {param.name.value} = {_empty(param.default)}\n'
        checks.append(template(text, statement=True))
        param.default = template('None')
        if param.annotation:
            annotation = param.annotation
            annotation.annotation = template('__a | None', {'__a': annotation.annotation})
    statements = list(node.body.body)
    start = 1 if _is_docstring(statements[0]) else 0
    node.body.body = [*statements[:start], *checks, *statements[start:]]
