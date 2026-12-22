from splin import template
from splin.operator import replace_with
from splin.operator import traverse as walk
from splin.types import is_attribute, is_expr, is_function_def, is_lambda, is_name, type_of

ASYNCIO = ('sleep', 'gather', 'wait', 'wait_for')


def _dotted(node):
    if is_name(node):
        return node.value
    if is_attribute(node) and is_name(node.value):
        return f'{node.value.value}.{node.attr.value}'
    return ''


def report(path):
    return f"Add missing 'await' before '{_dotted(path.node.func)}'"


def _is_coroutine(function):
    yields = []
    walk(function, {'Yield': yields.append})
    return bool(function.node.asynchronous) and not function.node.decorators and not yields


def _is(*kinds):
    return lambda path: type_of(path.node) in kinds


def _defines(body, name):
    """Is 'name' a coroutine of this block?"""
    found = [
        index
        for index, statement in enumerate(body.node.body)
        if is_function_def(statement) and statement.name.value == name
    ]
    return bool(found) and _is_coroutine(body.get(f'body.{found[-1]}'))


def _is_param(function, name):
    params = function.node.params
    every = [*params.posonly_params, *params.params, *params.kwonly_params]
    return any(param.name.value == name for param in every)


def _is_awaitable(call, function):
    name = _dotted(call.node.func)
    module, _, attr = name.rpartition('.')
    if module == 'asyncio':
        return attr in ASYNCIO
    if module == 'self':
        owner = function.find_parent(_is('ClassDef'))
        return owner is not None and _defines(owner.get('body'), attr)
    if module or not name or _is_param(function, name):
        return False
    root = function.find_parent(_is('Module'))
    return _defines(root, name)


def include():
    return ['Call']


def filter(path):
    if not is_expr(path.parent.node):
        return False
    function = path.find_parent(_is('FunctionDef', 'Lambda'))
    if function is None or is_lambda(function.node):
        return False
    return bool(function.node.asynchronous) and _is_awaitable(path, function)


def fix(path):
    replace_with(path, template('await __a', {'__a': path.node}))
