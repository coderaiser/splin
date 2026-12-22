from splin import template
from splin.operator import compare, get_path_after_imports, replace_with
from splin.operator import traverse as walk
from splin.types import is_indented_block, is_simple_statement_line, type_of

IMPORT = 'from contextlib import suppress'


def report():
    return "Use 'suppress()' instead of 'try' with 'pass'"


def include():
    return ['Try']


def _is_pass(body):
    if not is_indented_block(body) or len(body.body) != 1:
        return False
    line = body.body[0]
    return is_simple_statement_line(line) and [type_of(small) for small in line.body] == ['Pass']


def filter(path):
    node = path.node
    if node.orelse or node.finalbody or not is_indented_block(node.body):
        return False
    if len(node.handlers) != 1:
        return False
    handler = node.handlers[0]
    if not handler.type or handler.name or not _is_pass(handler.body):
        return False
    return not _is_taken(path.find(lambda found: not found.parent))


def _is_taken(root):
    """Does the module have its own 'suppress'?"""
    found = []

    def named(use):
        found.append(use.node.name.value == 'suppress')

    def assigned(use):
        found.append(getattr(use.node.target, 'value', None) == 'suppress')

    visitors = {'FunctionDef': named, 'ClassDef': named, 'Param': named, 'AssignTarget': assigned}
    walk(root, visitors)
    return any(found)


def _types(node):
    if type_of(node) == 'Tuple':
        return [element.value for element in node.elements]
    return [node]


def _is_imported(root):
    found = []

    def visit(use):
        node = use.node
        if (
            getattr(node.module, 'value', None) == 'contextlib'
            and type_of(node.names) != 'ImportStar'
        ):
            found.extend(alias.name.value == 'suppress' for alias in node.names)

    walk(root, {'ImportFrom': visit})
    lines = [compare(line, IMPORT) for line in root.node.body]
    return any(found) or any(lines)


def _import(root):
    body = list(root.node.body)
    index = body.index(get_path_after_imports(root.node.body))
    root.node.body = [*body[:index], template(IMPORT, statement=True), *body[index:]]


def fix(path):
    node = path.node
    types = _types(node.handlers[0].type)
    variables = {f'__e{i}': kind for i, kind in enumerate(types)}
    items = ', '.join(f'__e{i}' for i in range(len(types)))
    text = f'with suppress({items}):\n    pass\n'
    statement = template(text, variables, statement=True)
    statement.body = node.body
    statement.leading_lines = node.leading_lines
    replace_with(path, statement)
    root = path.find(lambda found: not found.parent)
    if not _is_imported(root):
        _import(root)
