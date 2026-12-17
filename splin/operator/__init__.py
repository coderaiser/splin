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
