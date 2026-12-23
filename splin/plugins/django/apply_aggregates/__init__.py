from splin import template
from splin.operator import get_property
from splin.operator import traverse as walk
from splin.plugins._library import (
    imported,
    keyword_of,
    move_imports,
    mover,
    qualified,
)
from splin.types import isSimpleString

MODULES = ('django.contrib.postgres.aggregates', 'django.contrib.postgres.aggregates.general')
NAMES = ('BitAnd', 'BitOr', 'BitXor', 'StringAgg')
TABLE = {(module, name): ('django.db.models', name) for module in MODULES for name in NAMES}

_include, filter, _fix = mover(TABLE)


def report():
    return "Import the aggregate from 'django.db.models'"


def include():
    return ['ImportFrom']


def fix(path):
    is_new = 'Value' not in imported(path)
    extra = [('django.db.models', 'Value')] if _wrap_delimiters(path) and is_new else []
    move_imports(path, TABLE, extra)


def _delimiter(path):
    args = path.node.args
    found = get_property(args, 'delimiter')
    if not found and len(args) > 1 and not keyword_of(args[1]):
        found = args[1]
    return found if found and isSimpleString(found.value) else None


def _wrap_delimiters(path):
    wrapped = []

    def visit(call):
        name = qualified(call, call.node.func)
        if name not in [f'{module}.StringAgg' for module in MODULES]:
            return
        arg = _delimiter(call)
        if arg:
            arg.value = template('Value(__a)', {'__a': arg.value})
            wrapped.append(arg)

    walk(path.scope.get_program_parent().path, {'Call': visit})
    return wrapped
