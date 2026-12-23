from splin.operator import createTypeChecker, references, replace_with
from splin.operator import traverse as walk
from splin.types import isAwait, isCall, isModule

WAITS = ('Await', 'Yield')


def report(path):
    return f"Remove useless 'async' of '{path.node.name.value}'"


def include():
    return ['FunctionDef']


def filter(path):
    function = path.node
    is_private = isModule(path.parent.node) and function.name.value.startswith('_')
    if not is_private or not function.asynchronous or function.decorators or _waits(path):
        return False
    return _calls(path) is not None


def fix(path):
    for call in _calls(path):
        replace_with(call.parent, call.node)
    path.node.asynchronous = None


_is_async = createTypeChecker(
    [
        '+: node.asynchronous -> +',
    ]
)


def _waits(function):
    found = []
    visitors = dict.fromkeys(WAITS, found.append)
    for kind in ('For', 'With', 'CompFor'):
        visitors[kind] = lambda path: _is_async(path) and found.append(path)
    walk(function, visitors)
    return bool(found)


def _calls(function):
    """Awaited calls of the function, or None when it is used in another way."""
    module = function.parent
    name = function.node.name.value
    found = []
    for index in range(len(module.node.body)):
        for use in references(module.get(f'body.{index}'), name):
            call = use.parent
            is_awaited = (
                call
                and isCall(call.node)
                and call.node.func == use.node
                and call.parent
                and isAwait(call.parent.node)
            )
            if not is_awaited:
                return None
            found.append(call)
    return found
