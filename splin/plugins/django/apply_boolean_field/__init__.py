from splin.operator import traverse as walk
from splin.plugins._library import find_keyword, keyword_arg, mover, qualified
from splin.types import is_call

OLD = 'django.db.models.NullBooleanField'

_include, _filter, _fix = mover(
    {('django.db.models', 'NullBooleanField'): ('django.db.models', 'BooleanField')}
)


def report():
    return "Use 'BooleanField(null=True)' instead of 'NullBooleanField()'"


def include():
    return [*_include(), 'Call']


def _is_migration(path):
    found = []
    root = path.find(lambda node: not node.parent)
    walk(root, {'ClassDef': lambda node: found.append(node.node.name.value)})
    return 'Migration' in found


def filter(path):
    is_old = qualified(path, path.node.func) == OLD if is_call(path.node) else _filter(path)
    return is_old and not _is_migration(path)


def fix(path):
    if not is_call(path.node):
        _fix(path)
    elif not find_keyword(path.node.args, 'null'):
        path.node.args = [*path.node.args, keyword_arg('null=True')]
