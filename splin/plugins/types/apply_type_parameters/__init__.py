from splin import template
from splin.operator import remove
from splin.operator import traverse as walk
from splin.types import is_name, is_simple_statement_line, type_of


def _root(path):
    while path.parent:
        path = path.parent
    return path


def _name(path):
    return path.node.targets[0].target.value


def report(path):
    return f"Use type parameter '{_name(path)}' instead of 'TypeVar'"


def include():
    return ['Assign']


def _is_type_var(node):
    """'T = TypeVar('T')', without bounds and constraints."""
    target = node.targets[0].target
    value = node.value
    if len(node.targets) != 1 or not is_name(target) or type_of(value) != 'Call':
        return False
    if not is_name(value.func) or value.func.value != 'TypeVar' or len(value.args) != 1:
        return False
    return getattr(value.args[0].value, 'raw_value', None) == target.value


def _uses(path, name):
    found = []
    walk(path, {'Name': lambda use: found.append(use.node.value == name)})
    return sum(found)


def _annotated(function, name):
    """How many times the annotations of the function have the name."""
    found = []
    walk(function, {'Annotation': lambda use: found.append(_uses(use, name))})
    return sum(found)


def _quoted(path, name):
    """How many strings are the name, as in '__all__'."""
    found = []
    walk(path, {'SimpleString': lambda use: found.append(use.node.raw_value == name)})
    return sum(found)


def _functions(path):
    """The functions that take the type, when nothing else uses it."""
    name = _name(path)
    root = _root(path)
    functions = []
    covered = 1
    for index, statement in enumerate(root.node.body):
        if type_of(statement) != 'FunctionDef':
            continue
        function = root.get(f'body.{index}')
        if _annotated(function, name):
            functions.append(function)
            covered += _uses(function, name)
    is_only = covered == _uses(root, name) and _quoted(root, name) == 1
    return functions if is_only else []


def filter(path):
    line = path.parent.node
    if not is_simple_statement_line(line) or len(line.body) != 1:
        return False
    return _is_type_var(path.node) and bool(_functions(path))


def fix(path):
    name = _name(path)
    for function in _functions(path):
        parameters = function.node.type_parameters
        names = [param.param.name.value for param in parameters.params] if parameters else []
        text = f'def f[{", ".join([*names, name])}]():\n    pass'
        function.node.type_parameters = template(text, statement=True).type_parameters
    remove(path)
