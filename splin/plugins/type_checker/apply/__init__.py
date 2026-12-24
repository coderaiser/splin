from splin import template
from splin.operator import createTypeChecker, replace_with
from splin.operator import traverse as walk
from splin.plugins.type_checker.apply._analyze import routes_of
from splin.types import isFunctionDef, isModule


def report(path):
    return f"Apply type checker to '{_name_of(path)}'"


def fix(path):
    routes = ''.join(f'    {route},\n' for route in _routes(path))
    checker = f'createTypeChecker([\n{routes}])'
    if not isFunctionDef(path):
        replace_with(path.get('value'), template(checker))
        return
    assignment = template(f'{path.node.name.value} = {checker}', statement=True)
    assignment.leading_lines = path.node.leading_lines
    replace_with(path, assignment)


def traverse(*, push):
    def visit(path):
        if _routes(path):
            push(path)

    return {'FunctionDef': visit, 'Assign': visit}


def _name_of(path):
    if isFunctionDef(path):
        return path.node.name.value
    return path.node.targets[0].target.value


def _routes(path):
    if isFunctionDef(path):
        node = path.node
        if node.decorators or node.asynchronous:
            return None
        return _analyze(path, path, node.params, path.get('body'))
    if not _is_named_lambda(path):
        return None
    value = path.get('value')
    return _analyze(path, path.parent, value.node.params, value.get('body'))


_is_named_lambda = createTypeChecker(
    [
        ('-: node.value -> !Lambda',),
        ('-: node.targets.length', '!=', 1),
        ('-: node.targets.0.target -> !Name',),
        ('-: parent.node -> !SimpleStatementLine',),
        ('+: parent.node.body.length', '=', 1),
    ]
)


def _analyze(path, statement, params, body):
    if not isModule(statement.parent) or _has_comments(body):
        return None
    return routes_of(path, statement, _name_of(path), params, body.node)


def _has_comments(body):
    comments = []
    walk(body, {'Comment': comments.append})
    return bool(comments)
