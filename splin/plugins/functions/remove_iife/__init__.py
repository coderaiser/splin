from splin import template
from splin.operator import replace_with
from splin.operator import traverse as walk
from splin.types import isCall, isLambda, isName, isParam, type_of

ATOMS = ('Call', 'Attribute', 'Name', 'Integer', 'Float', 'SimpleString', 'List', 'Dict')


def report():
    return 'Remove an immediately called lambda'


def include():
    return ['Call']


def filter(path):
    node = path.node
    if not isLambda(node.func) or any(arg.keyword or arg.star for arg in node.args):
        return False
    names = _names(node.func.params)
    if names is None or len(names) != len(node.args):
        return False
    body = node.func.body
    if not names:
        return type_of(body) in ATOMS
    return _is_forwarded(body, names) and _is_free(path, names)


def fix(path):
    node = path.node
    body = node.func.body
    if not node.args:
        replace_with(path, body)
        return
    variables = {'__a': body.func, '__b': list(node.args)}
    replace_with(path, template('__a(__b)', variables))


def _names(params):
    others = (params.kwonly_params, params.posonly_params, params.star_kwarg)
    if any(others) or isParam(params.star_arg):
        return None
    if any(param.default for param in params.params):
        return None
    return [param.name.value for param in params.params]


def _is_forwarded(body, names):
    if not isCall(body) or len(body.args) != len(names):
        return False
    return all(
        not arg.keyword and not arg.star and isName(arg.value) and arg.value.value == name
        for arg, name in zip(body.args, names, strict=True)
    )


def _is_free(path, names):
    found = []
    walk(path.get('func.body.func'), {'Name': lambda use: found.append(use.node.value)})
    return not set(found) & set(names)
