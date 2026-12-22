from splin import template
from splin.operator import get_binding, remove, replace_with
from splin.types import is_name, is_simple_statement_line, type_of


def report():
    return "Use 'sorted()' instead of 'sort()'"


def include():
    return ['Assign']


def _sort(statement, name):
    """The call 'name.sort()'."""
    if not is_simple_statement_line(statement) or len(statement.body) != 1:
        return None
    small = statement.body[0]
    call = small.value if type_of(small) == 'Expr' else None
    if not call or type_of(call) != 'Call' or type_of(call.func) != 'Attribute':
        return None
    is_sort = call.func.attr.value == 'sort' and getattr(call.func.value, 'value', None) == name
    return call if is_sort and all(arg.keyword for arg in call.args) else None


def _next(path):
    """The position of the statement after 'a = list(x)'."""
    node = path.node
    line = path.parent.node
    value = node.value
    if not is_simple_statement_line(line) or len(line.body) != 1 or len(node.targets) != 1:
        return None
    if not is_name(node.targets[0].target) or type_of(value) != 'Call' or len(value.args) != 1:
        return None
    if getattr(value.func, 'value', None) != 'list' or value.args[0].star:
        return None
    statements = path.parent.parent.node.body
    index = next(i for i, statement in enumerate(statements) if statement == line) + 1
    if index == len(statements) or not _sort(statements[index], node.targets[0].target.value):
        return None
    return index


def filter(path):
    return _next(path) is not None and not get_binding(path, 'sorted')


def fix(path):
    line = path.parent.parent.get(f'body.{_next(path)}')
    name = path.node.targets[0].target.value
    keywords = _sort(line.node, name).args
    variables = {'__a': path.node.value.args[0].value}
    variables |= {f'__k{i}': arg.value for i, arg in enumerate(keywords)}
    extra = ''.join(f', {arg.keyword.value}=__k{i}' for i, arg in enumerate(keywords))
    replace_with(path.get('value'), template(f'sorted(__a{extra})', variables))
    remove(line)
