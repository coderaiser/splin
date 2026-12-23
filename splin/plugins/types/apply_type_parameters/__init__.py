from splin import template
from splin.operator import createTypeChecker, remove
from splin.operator import traverse as walk
from splin.types import isFunctionDef


def report(path):
    return f"Use type parameter '{_name(path)}' instead of 'TypeVar'"


def include():
    return ['Assign']


def fix(path):
    name = _name(path)
    for function in _functions(path):
        parameters = function.node.type_parameters
        names = [param.param.name.value for param in parameters.params] if parameters else []
        text = f'def f[{", ".join([*names, name])}]():\n    pass'
        function.node.type_parameters = template(text, statement=True).type_parameters
    remove(path)


def _name(path):
    return path.node.targets[0].target.value


def _names_itself(node):
    name = getattr(node.value.args[0].value, 'raw_value', None)
    return name == node.targets[0].target.value


_is_type_var = createTypeChecker(
    [
        ('-: targets.length', '!=', 1),
        ('-: targets.0.target -> !Name',),
        ('-: value -> !Call',),
        ('-: value.func -> !Name',),
        ('-: value.func.value', '!=', 'TypeVar'),
        ('-: value.args.length', '!=', 1),
        ('+', _names_itself),
    ]
)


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
    root = path.find(lambda found: not found.parent)
    functions = []
    covered = 1
    for index, statement in enumerate(root.node.body):
        if not isFunctionDef(statement):
            continue
        function = root.get(f'body.{index}')
        if _annotated(function, name):
            functions.append(function)
            covered += _uses(function, name)
    is_only = covered == _uses(root, name) and _quoted(root, name) == 1
    return functions if is_only else []


def _has_functions(path):
    return bool(_functions(path))


filter = createTypeChecker(
    [
        ('-: parent.node -> !SimpleStatementLine',),
        ('-: parent.node.body.length', '!=', 1),
        ('-: node -> !', _is_type_var),
        ('+', _has_functions),
    ]
)
