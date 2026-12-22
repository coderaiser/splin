from splin import template
from splin.operator import is_identical, replace_with, scope_of
from splin.types import is_function_def, is_name, is_simple_statement_line, type_of

PURE = ('abs', 'bool', 'isinstance', 'len')


def include():
    return ['Assign']


def _assign(line):
    if not is_simple_statement_line(line) or len(line.body) != 1:
        return None
    assign = line.body[0]
    if type_of(assign) != 'Assign' or len(assign.targets) != 1:
        return None
    return assign if is_name(assign.targets[0].target) else None


def _is_pure(value):
    if type_of(value) != 'Call' or not is_name(value.func) or value.func.value not in PURE:
        return False
    return all(is_name(arg.value) for arg in value.args)


def _first(path):
    """The name that already has the same value."""
    block = path.parent.parent.node
    statements = block.body
    index = next(i for i, line in enumerate(statements) if line == path.parent.node)
    previous = _assign(statements[index - 1]) if index else None
    current = _assign(path.parent.node)
    if not previous or not current or not _is_pure(current.value):
        return None
    name = previous.targets[0].target.value
    used = [arg.value.value for arg in current.value.args]
    if name in used or current.targets[0].target.value in (name, *used):
        return None
    return name if is_identical(previous.value, current.value) else None


def report(path):
    return f"Reuse '{_first(path)}' instead of the same call"


def filter(path):
    return is_function_def(scope_of(path).node) and bool(_first(path))


def fix(path):
    replace_with(path.get('value'), template(_first(path)))
