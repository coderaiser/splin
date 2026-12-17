from splin import babel
from splin.compare import compare, get_template_values, root_name

__all__ = [
    'add_args',
    'bind',
    'compare',
    'get_template_values',
    'remove',
    'replace_with',
    'traverse',
    'uses_unbound',
]


def remove(path):
    return path.remove()


def replace_with(path, node):
    return path.replace_with(node)


def _bind_one(key, visitor):
    if key.isidentifier():
        return {key: visitor}

    def visit(path):
        if compare(path.node, key):
            visitor(path)

    return {root_name(key): visit}


def bind(visitors):
    return [_bind_one(key, visitor) for key, visitor in visitors.items()]


def traverse(path, visitors):
    for bound in bind(visitors):
        babel.traverse(path.node, bound)


def _add_positional(params, names):
    missing = names[len(params.params) :]
    if not missing:
        return False
    added = babel.template(f'lambda {", ".join(missing)}: 0').params.params
    params.params = [*params.params, *added]
    return True


def _add_keyword_only(params, names):
    present = [param.name.value for param in params.kwonly_params]
    missing = [name for name in names if name not in present]
    if not missing:
        return False
    added = babel.template(f'lambda *, {", ".join(missing)}: 0').params
    if babel.type_of(params.star_arg) == 'MaybeSentinel':
        params.star_arg = added.star_arg
    params.kwonly_params = [*params.kwonly_params, *added.kwonly_params]
    return True


def add_args(path, names, *, keyword_only=False):
    params = path.node.params
    if keyword_only:
        return _add_keyword_only(params, names)
    return _add_positional(params, names)


_BINDERS = {
    'AnnAssign': 'target',
    'AsName': 'name',
    'AssignTarget': 'target',
    'AugAssign': 'target',
    'ClassDef': 'name',
    'CompFor': 'target',
    'For': 'target',
    'FunctionDef': 'name',
    'ImportAlias': 'name',
    'NamedExpr': 'target',
    'Param': 'name',
}
_NOT_READS = {'Arg': 'keyword', 'Attribute': 'attr'}


def _is_field(found, field):
    child = found.parent.get(field)
    return babel.is_node(child.node) and found.position == child.position


def _role(found, name):
    if found.node.value != name:
        return ''
    kind = babel.type_of(found.parent.node)
    if kind in _NOT_READS and _is_field(found, _NOT_READS[kind]):
        return ''
    if kind in _BINDERS and _is_field(found, _BINDERS[kind]):
        return 'bind'
    return 'read'


def uses_unbound(path, name):
    roles = []
    traverse(path, {'Name': lambda found: roles.append(_role(found, name))})
    return 'read' in roles and 'bind' not in roles
