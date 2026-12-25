from splin import template
from splin.operator import compare, get_binding, replace_with
from splin.types import isFunctionDef, isName, isSimpleStatementLine, type_of

SCOPES = ('FunctionDef', 'ClassDef')
LITERALS = ('Integer', 'Float', 'SimpleString', 'Name', 'Call', 'List', 'Dict', 'Tuple')


def report():
    return "Use 'stub()' instead of creating a function"


def traverse(*, push):
    def visit(path):
        is_candidate = _is_plain(path.node) and _is_in_test(path) and _stubbed(path.node)
        if is_candidate and not _is_used_before(path):
            push(path)

    return {'FunctionDef': visit}


def fix(path):
    text, variables = _stubbed(path.node)
    statement = template(f'__name = {text}', variables, statement=True)
    replace_with(path, statement.with_changes(leading_lines=path.node.leading_lines))


def _is_plain(node):
    params = node.params
    given = [*params.params, *params.kwonly_params, *params.posonly_params]
    return not node.decorators and not given and type_of(params.star_arg) == 'MaybeSentinel'


def _is_in_test(path):
    owner = path.find_parent(lambda found: type_of(found.node) in SCOPES)
    return bool(owner) and any(_is_test(item.decorator) for item in _decorators(owner.node))


def _decorators(node):
    return node.decorators if isFunctionDef(node) else []


def _is_test(decorator):
    return any(compare(decorator, template) for template in ('test(__a)', 'test.only(__a)'))


def _is_used_before(path):
    name = path.node.name.value
    binding = get_binding(path, name)
    line = path.position['line']
    used = (found.position['line'] for found in binding.reference_paths)
    return not binding.constant or any(found < line for found in used)


def _only_statement(node):
    body = node.body.body
    if len(body) != 1:
        return None
    if isSimpleStatementLine(body[0]):
        body = body[0].body
    return body[0] if len(body) == 1 else None


def _stubbed(node):
    statement = _only_statement(node)
    variables = {'__name': node.name}
    kind = type_of(statement) if statement else ''
    if not node.asynchronous:
        return ('stub()', variables) if kind == 'Pass' else None
    if kind == 'Pass' or (kind == 'Return' and not statement.value):
        return 'stub().resolves(None)', variables
    if kind == 'Return':
        return _with_value('resolves', statement.value, variables)
    if kind == 'Raise' and statement.exc and not statement.cause:
        return _with_value('rejects', statement.exc, variables)
    return None


def _with_value(method, value, variables):
    if type_of(value) not in LITERALS or (isName(value) and value.value == 'self'):
        return None
    return f'stub().{method}(__value)', {**variables, '__value': value}
