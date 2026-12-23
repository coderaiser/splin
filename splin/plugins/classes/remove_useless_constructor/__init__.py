from splin import template
from splin.operator import createTypeChecker, remove, replace_with
from splin.types import isAttribute, isCall, isIndentedBlock, isParam, isSimpleStatementLine


def report():
    return "Remove useless '__init__'"


def include():
    return ['FunctionDef']


def fix(path):
    if len(path.parent.node.body) > 1:
        remove(path)
        return
    replace_with(path, template('pass', statement=True))


def _call(node):
    """'super().__init__(a, b)', the only line of the function."""
    body = node.body
    if not isIndentedBlock(body) or len(body.body) != 1:
        return None
    line = body.body[0]
    if not isSimpleStatementLine(line) or len(line.body) != 1:
        return None
    call = getattr(line.body[0], 'value', None)
    if not call or not isCall(call) or not isAttribute(call.func):
        return None
    owner = call.func.value
    if call.func.attr.value != '__init__' or not isCall(owner) or owner.args:
        return None
    return call if getattr(owner.func, 'value', None) == 'super' else None


def _is_plain(params):
    """Only names, without defaults, annotations and stars."""
    if params.kwonly_params or params.posonly_params or params.star_kwarg:
        return False
    if isParam(params.star_arg):
        return False
    return not any(param.default or param.annotation for param in params.params)


def _passes_params(node):
    call = _call(node)
    names = [param.name.value for param in node.params.params][1:]
    given = [getattr(arg.value, 'value', None) for arg in call.args]
    return given == names and not any(arg.star or arg.keyword for arg in call.args)


filter = createTypeChecker(
    [
        ('-: parent.parent.node -> !ClassDef',),
        ('-: parent.parent.node.bases -> -',),
        ('-: node.name.value', '!=', '__init__'),
        ('-: node.decorators -> +',),
        ('-: node -> !', _call),
        ('-: node.params -> !', _is_plain),
        ('+: node', _passes_params),
    ]
)
