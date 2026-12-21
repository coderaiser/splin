from splin.operator import get_binding, is_referenced, remove, replace_with, scope_of
from splin.types import is_function_def, is_name, is_simple_statement_line

DYNAMIC = ('locals', 'vars', 'eval', 'exec')


def report(path):
    return f"Avoid useless variable '{path.get('value').node.value}'"


def include():
    return ['Return', 'Assign']


def _previous(statement):
    body = statement.parent.node.body
    index = next(i for i, item in enumerate(body) if item == statement.node)
    return body[index - 1] if index else None


def _is_single(line):
    return is_simple_statement_line(line) and len(line.body) == 1


def _is_set_just_before(path):
    value = path.node.value
    if value is None or not is_name(value) or not _is_single(path.parent.node):
        return False
    previous = _previous(path.parent)
    if previous is None or not _is_single(previous):
        return False
    targets = getattr(previous.body[0], 'targets', [])
    target = targets[0].target if len(targets) == 1 else None
    return bool(target) and is_name(target) and target.value == value.value


def _declaration(path):
    if not _is_set_just_before(path):
        return None
    scope = scope_of(path)
    if not is_function_def(scope.node) or any(is_referenced(scope, name) for name in DYNAMIC):
        return None
    binding = get_binding(path, path.node.value)
    if not binding or binding.kind != 'var' or not binding.constant or binding.references != 1:
        return None
    return binding.path


def filter(path):
    declaration = _declaration(path)
    return bool(declaration) and not _declaration(declaration)


def fix(path):
    declaration = _declaration(path)
    line = declaration.parent
    comments = line.node.leading_lines
    replace_with(path.get('value'), declaration.node.value)
    if comments:
        path.parent.node.leading_lines = comments
    remove(line)
