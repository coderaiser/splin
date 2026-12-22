from splin.operator import remove, scope_of
from splin.plugins.for_in._index import count, is_element_of, length_of, range_of, replace_loop
from splin.types import is_name, is_simple_statement_line, type_of

NAMED_TWICE = 2


def report():
    return "Use 'for item in' instead of the length variable"


def include():
    return ['For']


def _declaration(path):
    """The line 'n = len(items)' just before the loop."""
    name = range_of(path.node)
    statements = path.parent.node.body
    index = next(i for i, statement in enumerate(statements) if statement == path.node)
    line = statements[index - 1]
    if not index or not is_name(name) or not is_simple_statement_line(line):
        return None
    assign = line.body[0]
    if len(line.body) != 1 or type_of(assign) != 'Assign' or len(assign.targets) != 1:
        return None
    target = assign.targets[0].target
    items = length_of(assign.value)
    if not is_name(target) or target.value != name.value or not items:
        return None
    return (index - 1, items) if count(scope_of(path), name.value) == NAMED_TWICE else None


def filter(path):
    found = _declaration(path)
    return bool(found) and is_element_of(path, found[1])


def fix(path):
    index, _ = _declaration(path)
    line = path.parent.get(f'body.{index}')
    path.node.leading_lines = line.node.leading_lines
    replace_loop(path)
    remove(line)
