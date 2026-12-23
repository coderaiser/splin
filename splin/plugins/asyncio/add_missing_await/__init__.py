from splin import template
from splin.operator import createTypeChecker, get_binding, replace_with
from splin.operator import traverse as walk
from splin.types import isAttribute, isFunctionDef, isName, type_of

ASYNCIO = ('sleep', 'gather', 'wait', 'wait_for')


def report(path):
    return f"Add missing 'await' before '{_dotted(path.node.func)}'"


def include():
    return ['Call']


def fix(path):
    replace_with(path, template('await __a', {'__a': path.node}))


def _dotted(node):
    if isName(node):
        return node.value
    if isAttribute(node) and isName(node.value):
        return f'{node.value.value}.{node.attr.value}'
    return ''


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
        if isFunctionDef(statement) and statement.name.value == name
    ]
    return bool(found) and _is_coroutine(body.get(f'body.{found[-1]}'))


def _is_awaitable(call, function):
    name = _dotted(call.node.func)
    module, _, attr = name.rpartition('.')
    if module == 'asyncio':
        return attr in ASYNCIO
    if module == 'self':
        owner = function.find_parent(_is('ClassDef'))
        return owner is not None and _defines(owner.get('body'), attr)
    binding = None if module or not name else get_binding(function, name)
    if module or not name or (binding and binding.kind == 'param'):
        return False
    root = function.find_parent(_is('Module'))
    return _defines(root, name)


isAsync = createTypeChecker(['+: node.asynchronous -> +'])


def isInside(check):
    def inside(path):
        return check(path.find_parent(isFunctionDef))

    return inside


def isAwaited(path):
    return _is_awaitable(path, path.find_parent(isFunctionDef))


filter = createTypeChecker(
    [
        ('-: parent -> !Expr',),
        ('-: -> !', isInside(isAsync)),
        ('+', isAwaited),
    ]
)
