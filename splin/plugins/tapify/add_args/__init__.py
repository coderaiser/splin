from splin import template
from splin.operator import add_args as _add_args
from splin.operator import get_binding
from splin.operator import traverse as _traverse
from splin.types import isName

DECORATORS = ('test', 'test.only', 'test.skip')
KEYWORDS = ('', 'async ')
OPERATORS = ('equal', 'deep_equal', 'not_ok')
TEMPLATES = tuple(
    f'@{decorator}(__args)\n{keyword}def __name():\n    __body'
    for decorator in DECORATORS
    for keyword in KEYWORDS
)


def report():
    return "Argument 't' is missing"


def match():
    return dict.fromkeys(TEMPLATES, _uses_t)


def replace():
    return dict.fromkeys(TEMPLATES, _transform)


def _uses_t(_variables, path):
    uses = []
    _traverse(path, {'Name': lambda name: uses.append(name.node.value == 't')})
    return any(uses) or bool(_bare_operators(path))


def _transform(_variables, path):
    for call in _bare_operators(path):
        call.node.func = template(f't.{call.node.func.value}')
    _add_args(path, ['t'])


def _bare_operators(path):
    """The operators that an async test calls without 't'."""
    found = []
    if not path.node.asynchronous:
        return found

    def visit(call):
        name = call.node.func
        if isName(name) and name.value in OPERATORS and not get_binding(call, name.value):
            found.append(call)

    _traverse(path, {'Call': visit})
    return found
