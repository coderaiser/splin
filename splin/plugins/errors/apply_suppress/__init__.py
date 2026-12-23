from splin import template
from splin.operator import compare, createTypeChecker, get_path_after_imports, replace_with
from splin.operator import traverse as walk
from splin.types import isImportStar, isIndentedBlock, isTuple

IMPORT = 'from contextlib import suppress'


def report():
    return "Use 'suppress()' instead of 'try' with 'pass'"


def include():
    return ['Try']


def filter(path):
    node = path.node
    if node.orelse or node.finalbody or not isIndentedBlock(node.body):
        return False
    if len(node.handlers) != 1:
        return False
    handler = node.handlers[0]
    if not handler.type or handler.name or not _is_pass(handler.body):
        return False
    return not _is_taken(path.find(lambda found: not found.parent))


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


_is_pass = createTypeChecker(
    [
        ('-: -> !IndentedBlock',),
        ('-: body.length', '!=', 1),
        ('-: body.0 -> !SimpleStatementLine',),
        ('-: body.0.body.length', '!=', 1),
        ('+: body.0.body.0 -> Pass',),
    ]
)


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
    if isTuple(node):
        return [element.value for element in node.elements]
    return [node]


def _is_imported(root):
    found = []

    def visit(use):
        node = use.node
        if getattr(node.module, 'value', None) == 'contextlib' and not isImportStar(node.names):
            found.extend(alias.name.value == 'suppress' for alias in node.names)

    walk(root, {'ImportFrom': visit})
    lines = [compare(line, IMPORT) for line in root.node.body]
    return any(found) or any(lines)


def _import(root):
    body = list(root.node.body)
    index = body.index(get_path_after_imports(root.node.body))
    root.node.body = [*body[:index], template(IMPORT, statement=True), *body[index:]]
