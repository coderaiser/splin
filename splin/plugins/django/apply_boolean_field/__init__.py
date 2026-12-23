from splin.operator import get_property
from splin.operator import traverse as walk
from splin.plugins._library import keyword_arg, mover, qualified
from splin.types import isCall

OLD = 'django.db.models.NullBooleanField'

_include, _filter, _fix = mover(
    {('django.db.models', 'NullBooleanField'): ('django.db.models', 'BooleanField')}
)


def report():
    return "Use 'BooleanField(null=True)' instead of 'NullBooleanField()'"


def include():
    return [*_include(), 'Call']


def filter(path):
    is_old = qualified(path, path.node.func) == OLD if isCall(path.node) else _filter(path)
    return is_old and not _is_migration(path)


def fix(path):
    if not isCall(path.node):
        _fix(path)
    elif not get_property(path.node.args, 'null'):
        path.node.args = [*path.node.args, keyword_arg('null=True')]


def _is_migration(path):
    found = []
    root = path.scope.get_program_parent().path
    walk(root, {'ClassDef': lambda node: found.append(node.node.name.value)})
    return 'Migration' in found
