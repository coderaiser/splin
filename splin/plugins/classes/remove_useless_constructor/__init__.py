from splin import template
from splin.operator import remove, replace_with
from splin.types import (
    is_attribute,
    is_call,
    is_class_def,
    is_indented_block,
    is_param,
    is_simple_statement_line,
)


def report():
    return "Remove useless '__init__'"


def include():
    return ['FunctionDef']


def _call(node):
    """'super().__init__(a, b)', the only line of the function."""
    body = node.body
    if not is_indented_block(body) or len(body.body) != 1:
        return None
    line = body.body[0]
    if not is_simple_statement_line(line) or len(line.body) != 1:
        return None
    call = getattr(line.body[0], 'value', None)
    if not call or not is_call(call) or not is_attribute(call.func):
        return None
    owner = call.func.value
    if call.func.attr.value != '__init__' or not is_call(owner) or owner.args:
        return None
    return call if getattr(owner.func, 'value', None) == 'super' else None


def _is_plain(params):
    """Only names, without defaults, annotations and stars."""
    if params.kwonly_params or params.posonly_params or params.star_kwarg:
        return False
    if is_param(params.star_arg):
        return False
    return not any(param.default or param.annotation for param in params.params)


def filter(path):
    node = path.node
    owner = path.parent.parent
    if not owner or not is_class_def(owner.node) or not owner.node.bases:
        return False
    call = _call(node)
    if node.name.value != '__init__' or node.decorators or not call or not _is_plain(node.params):
        return False
    names = [param.name.value for param in node.params.params][1:]
    given = [getattr(arg.value, 'value', None) for arg in call.args]
    return given == names and not any(arg.star or arg.keyword for arg in call.args)


def fix(path):
    if len(path.parent.node.body) > 1:
        remove(path)
        return
    replace_with(path, template('pass', statement=True))
