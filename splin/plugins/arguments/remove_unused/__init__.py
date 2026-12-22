from splin.operator import (
    get_binding,
    is_quoted,
    is_referenced,
    references,
    remove,
    scope_of,
)
from splin.types import is_call, is_function_def

DYNAMIC = ('locals', 'vars', 'eval', 'exec')


def report(path):
    return f"Avoid unused argument: '{path.node.name.value}'"


def include():
    return ['Param']


def _function(param):
    parameters = param.parent
    function = parameters.parent
    return function if is_function_def(function.node) else None


def _is_private(function):
    name = function.node.name.value
    local = is_function_def(scope_of(function.parent).node)
    return local or (name.startswith('_') and not name.endswith('__'))


def _calls(function):
    name = function.node.name.value
    scope = scope_of(function.parent)
    uses = references(scope, name)
    calls = [
        use.parent for use in uses if is_call(use.parent.node) and use.parent.node.func == use.node
    ]
    plain = all(not arg.keyword and not arg.star for call in calls for arg in call.node.args)
    rebound = bool(getattr(get_binding(scope, name), 'constant_violations', None))
    escapes = rebound or len(calls) != len(uses) or is_quoted(scope, name)
    return calls if calls and plain and not escapes else None


def _index(function, param):
    positional = function.node.params.params
    return positional.index(param.node) if param.node in positional else None


def _is_unused(function, param):
    name = param.node.name.value
    return not any(is_referenced(function, used) for used in (name, *DYNAMIC))


def _target(param):
    function = _function(param)
    ok = function is not None and not function.node.decorators and _is_private(function)
    return function if ok else None


def filter(path):
    function = _target(path)
    return (
        function is not None
        and _index(function, path) is not None
        and _is_unused(function, path)
        and _calls(function) is not None
    )


def fix(path):
    function = _target(path)
    index = _index(function, path)
    for call in _calls(function):
        if index < len(call.node.args):
            remove(call.get(f'args.{index}'))
    remove(path)
