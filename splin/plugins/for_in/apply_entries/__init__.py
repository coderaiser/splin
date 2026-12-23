from splin import template
from splin.operator import createTypeChecker, get_template_values, remove, scope_of
from splin.operator import traverse as walk
from splin.types import isIndentedBlock, isName, isSimpleStatementLine


def report():
    return "Use 'items()' to get the key and the value"


def include():
    return ['For']


def filter(path):
    return bool(_found(path))


def fix(path):
    value = _found(path)
    variables = {'__k': path.node.target, '__v': value, '__d': path.node.iter}
    head = template('for __k, __v in __d.items():\n    pass\n', variables, statement=True)
    path.node.target = head.target
    path.node.iter = head.iter
    remove(path.get('body.body.0'))


_is_dict = createTypeChecker(
    [
        ('+: -> Dict',),
        ('+: -> DictComp',),
        ('-: -> !Call',),
        ('-: func -> !Name',),
        ('+: func.value', '=', 'dict'),
    ]
)


def _is_known(path, name):
    """Is 'name' a dict for sure?"""
    found = []

    def assign(use):
        names = [getattr(target.target, 'value', None) for target in use.node.targets]
        found.extend(_is_dict(use.node.value) for item in names if item == name)

    def param(use):
        if use.node.name.value == name:
            annotation = getattr(use.node.annotation, 'annotation', None)
            found.append(getattr(annotation, 'value', None) == 'dict')

    walk(scope_of(path), {'Assign': assign, 'Param': param})
    return bool(found) and all(found)


def _is_written(path, mapping):
    written = []

    def assign(use):
        values = [getattr(target.target, 'value', None) for target in use.node.targets]
        written.extend(getattr(value, 'value', None) == mapping for value in values)

    walk(path.get('body'), {'Assign': assign})
    return any(written)


def _found(path):
    """'v' of 'for k in d:' with 'v = d[k]' as the first line."""
    loop = path.node
    body = loop.body
    if not isName(loop.iter) or not isName(loop.target) or not isIndentedBlock(body):
        return None
    line = body.body[0]
    if len(body.body) == 1 or not isSimpleStatementLine(line) or len(line.body) != 1:
        return None
    values = get_template_values(line, f'__v = {loop.iter.value}[{loop.target.value}]')
    if not values or not isName(values['__v']):
        return None
    mapping = loop.iter.value
    if not _is_known(path, mapping) or _is_written(path, mapping):
        return None
    return values['__v']
