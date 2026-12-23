from splin.operator import createTypeChecker
from splin.operator import traverse as walk
from splin.types import isFunctionDef

SIGNATURE = (
    'declare',
    'exclude',
    'filter',
    'fix',
    'include',
    'match',
    'replace',
    'report',
    'traverse',
)
PLUGINS = ('declare', 'report')


def report():
    return 'Move utilities below the functions of the plugin'


def include():
    return ['Module']


def filter(path):
    return bool(_misplaced(path))


def fix(path):
    moved = _misplaced(path)
    body = [statement for statement in path.node.body if statement not in moved]
    last = max(index for index, statement in enumerate(body) if _is_signature(statement))
    path.node.body = [*body[: last + 1], *moved, *body[last + 1 :]]


_is_signature = createTypeChecker(
    [
        ('-: -> !FunctionDef',),
        ('+: name.value ->', SIGNATURE.__contains__),
    ]
)


_is_utility = createTypeChecker(
    [
        ('-', _is_signature),
        ('+: -> FunctionDef',),
        ('+: -> ClassDef',),
    ]
)


def _used_on_import(path, index, statement):
    """The names that are read before the module is loaded."""
    paths = [path.get(f'body.{index}')]
    if isFunctionDef(statement):
        decorators = range(len(statement.decorators))
        paths = [path.get(f'body.{index}.decorators.{i}') for i in decorators]
        paths.append(path.get(f'body.{index}.params'))
    return {*_names(found) for found in paths}


def _names(path):
    found = []
    walk(path, {'Name': lambda name: found.append(name.node.value)})
    return found


def _needed(path):
    """Utilities that the module calls on import, and what they call."""
    body = path.node.body
    utilities = {
        statement.name.value: (index, statement)
        for index, statement in enumerate(body)
        if _is_utility(statement)
    }
    names = set()
    for index, statement in enumerate(body):
        if not _is_utility(statement):
            names |= _used_on_import(path, index, statement)
    pending = [name for name in names if name in utilities]
    needed = set()
    while pending:
        name = pending.pop()
        if name in needed:
            continue
        needed.add(name)
        index, _ = utilities[name]
        inner = set(_names(path.get(f'body.{index}')))
        pending += [other for other in inner if other in utilities]
    return needed


def _misplaced(path):
    body = list(path.node.body)
    signatures = [index for index, statement in enumerate(body) if _is_signature(statement)]
    if not any(body[index].name.value in PLUGINS for index in signatures):
        return []
    needed = _needed(path)
    return [
        statement
        for statement in body[: signatures[-1]]
        if _is_utility(statement) and statement.name.value not in needed
    ]
