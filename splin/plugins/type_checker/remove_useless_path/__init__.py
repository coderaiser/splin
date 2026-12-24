from splin.operator import (
    createTypeChecker,
    extract,
    get_binding,
    is_quoted,
    references,
    set_literal_value,
)
from splin.plugins.type_checker._dsl import text_of, traverse_checkers, traverse_dsl
from splin.types import isAssign, isCall, isName


def report(path):
    text = text_of(path)
    return f"Avoid useless 'path': '{text}' -> '{_change(text)}'"


def fix(path):
    set_literal_value(path, _change(text_of(path)))


def traverse(*, push):
    def visit(path, _array):
        if _receives_path(path):
            traverse_dsl(_change, push)['Call'](path)

    return traverse_checkers(visit)


def _change(text):
    return text.replace(': path.', ': ', 1)


def _receives_path(call):
    owner = call.parent
    if isCall(owner):
        return _is_path(owner)
    if not isAssign(owner):
        return False
    module = owner.scope.get_program_parent().path
    name = extract(owner.node.targets[0].target) if _has_one_name(owner) else None
    if not name or is_quoted(module, name):
        return False
    if not name.startswith('_') and not get_binding(call, '__all__'):
        return False
    uses = references(module, name)
    return bool(uses) and all(isCall(use.parent) and _is_path(use.parent) for use in uses)


_has_one_name = createTypeChecker(
    [
        ('-: node.targets.length', '!=', 1),
        ('+: node.targets.0.target -> Name',),
    ]
)


def _is_path(call):
    args = call.node.args
    if not args:
        return False
    value = args[0].value
    if isName(value):
        return value.value == 'path'
    return getattr(getattr(value, 'attr', None), 'value', None) == 'path'
