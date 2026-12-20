from splin import template
from splin.operator import (
    compare,
    get_template_values,
    insert_after,
    replace_with,
)
from splin.operator import traverse as walk
from splin.plugins.splin._to_function import is_top_level
from splin.types import (
    is_dict,
    is_expr,
    is_function_def,
    is_lambda,
    is_simple_statement_line,
    is_simple_string,
)

TRAVERSE = 'def traverse(*, push):\n    __body'
VISITOR = 'def __a(__b):\n    __body'
INCLUDE = 'def include():\n    return [__a]'
GUARD_AND_PUSH = 2
DEF_AND_RETURN = 2


def report():
    return "Use 'include' instead of 'traverse'"


def _is_push(value):
    if compare(value, 'push'):
        return True
    found = get_template_values(value, 'lambda __a: push(__b)')
    return found is not None and compare(found['__b'].value, found['__a'].value)


def _is_entry(element):
    key = getattr(element, 'key', None)
    return key is not None and is_simple_string(key) and _is_push(element.value)


def _dict_of(statement):
    returned = get_template_values(statement, 'return __a')
    if returned is None or not is_dict(returned['__a']):
        return None
    return returned['__a'].elements


def _keys(path):
    found = get_template_values(path.node, TRAVERSE)
    if found is None or not is_top_level(path) or len(found['__body']) != 1:
        return None
    elements = _dict_of(found['__body'][0])
    if not elements or not all(_is_entry(element) for element in elements):
        return None
    return [element.key for element in elements]


def _own(path, root):
    found = path.parent
    while not (is_function_def(found.node) or is_lambda(found.node)):
        found = found.parent
    return found.node == root.node


def _returns(root):
    found = []

    def visit(path):
        if _own(path, root):
            found.append(path)

    walk(root, {'Return': visit})
    return found


def _count(root, name):
    found = []
    walk(root, {'Name': lambda path: found.append(path) if path.node.value == name else None})
    return len(found)


def _is_call(statement, code):
    if not is_simple_statement_line(statement) or len(statement.body) != 1:
        return False
    return is_expr(statement.body[0]) and compare(statement.body[0].value, code)


def _is_guarded(inner, variables):
    statements = variables['__body']
    if len(statements) < GUARD_AND_PUSH or not _is_call(
        statements[-1], f'push({variables["__b"].value})'
    ):
        return False
    if _count(inner, 'push') != 1:
        return False
    return all(path.node.value is None for path in _returns(inner))


def _visitor(path):
    found = get_template_values(path.node, TRAVERSE)
    if found is None or not is_top_level(path) or len(found['__body']) != DEF_AND_RETURN:
        return None
    inner = get_template_values(found['__body'][0], VISITOR)
    elements = _dict_of(found['__body'][1])
    if inner is None or elements is None or len(elements) != 1:
        return None
    key = getattr(elements[0], 'key', None)
    if (
        key is None
        or not is_simple_string(key)
        or not compare(elements[0].value, inner['__a'].value)
    ):
        return None
    function = path.get('body.body.0')
    return (key, function) if _is_guarded(function, inner) else None


def traverse(*, push):
    def visit(path):
        if _keys(path) is not None or _visitor(path) is not None:
            push(path)

    return {TRAVERSE: visit}


def _fix_visitor(path, key, function):
    last = len(function.node.body.body) - 1
    for found in _returns(function):
        replace_with(found, template('return False', statement=True).body[0])
    replace_with(function.get(f'body.body.{last}'), template('return True', statement=True))
    function.node.name = template('filter')
    replace_with(path, template(INCLUDE, {'__a': [key]}, statement=True))
    insert_after(path, function.node)


def fix(path):
    keys = _keys(path)
    if keys is not None:
        return replace_with(path, template(INCLUDE, {'__a': keys}, statement=True))
    return _fix_visitor(path, *_visitor(path))
