from splin.operator import add_args, compare_any, uses_unbound

TESTS = ['test(__args)', 'test.only(__args)', 'test.skip(__args)']


def report():
    return "Add 't' argument to the test"


def traverse(*, push):
    def visit(path):
        function = path.node
        if _is_test(function) and not _has_args(function) and uses_unbound(path.get('body'), 't'):
            push(path)

    return {'FunctionDef': visit}


def fix(path):
    add_args(path, ['t'])


def _is_test(function):
    return any(compare_any(item.decorator, TESTS) for item in function.decorators)


def _has_args(function):
    params = function.params
    named = [*params.kwonly_params, params.star_arg, params.star_kwarg]
    is_t = any(getattr(getattr(param, 'name', None), 'value', None) == 't' for param in named)
    return bool(params.params or params.posonly_params) or is_t
