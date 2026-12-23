from splin import template
from splin.operator import createTypeChecker, scope_of
from splin.operator import traverse as walk
from splin.types import isSimpleStatementLine


def report(path):
    return f"Use 'with' to close '{_name(path)}'"


def include():
    return ['Assign']


def filter(path):
    return bool(_range(path))


def fix(path):
    start, end = _range(path)
    block = path.parent.parent
    statements = list(block.node.body)
    variables = {'__a': path.node.value, '__b': path.node.targets[0].target}
    text = 'with __a as __b:\n    pass\n'
    statement = template(text, variables, statement=True)
    body = statement.body
    body.body = statements[start + 1 : end]
    statement.body = body
    statement.leading_lines = statements[start].leading_lines
    block.node.body = [*statements[:start], statement, *statements[end + 1 :]]


def _name(path):
    return path.node.targets[0].target.value


_is_open = createTypeChecker(
    [
        ('-: targets.length', '!=', 1),
        ('-: targets.0.target -> !Name',),
        ('-: value -> !Call',),
        ('-: value.func -> !Name',),
        ('+: value.func.value', '=', 'open'),
    ]
)


def _count(path, name):
    found = []
    walk(path, {'Name': lambda use: found.append(use.node.value == name)})
    return sum(found)


def _closes(path, name):
    found = []

    def visit(use):
        value = use.node.value
        found.append(use.node.attr.value == 'close' and getattr(value, 'value', None) == name)

    walk(path, {'Attribute': visit})
    return sum(found)


def _range(path):
    """The positions of 'f = open()' and of 'f.close()' in the same block."""
    line = path.parent.node
    block = path.parent.parent
    if not isSimpleStatementLine(line) or len(line.body) != 1 or not _is_open(path.node):
        return None
    name = _name(path)
    statements = block.node.body
    start = next(i for i, statement in enumerate(statements) if statement == line)
    ends = [i for i, item in enumerate(statements) if i > start + 1 and _is_close(item, name)]
    if not ends:
        return None
    used = sum(_count(block.get(f'body.{i}'), name) for i in range(start, ends[0] + 1))
    scope = scope_of(path)
    is_once = used == _count(scope, name) and _closes(scope, name) == 1
    return (start, ends[0]) if is_once else None


def _is_named(owner, name):
    return getattr(owner, 'value', None) == name


_is_close = createTypeChecker(
    [
        ('-: -> !SimpleStatementLine',),
        ('-: body.length', '!=', 1),
        ('-: body.0.value -> !Call',),
        ('-: body.0.value.args -> +',),
        ('-: body.0.value.func -> !Attribute',),
        ('-: body.0.value.func.attr.value', '!=', 'close'),
        ('+: body.0.value.func.value', _is_named),
    ]
)
