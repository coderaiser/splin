from splin import types
from splin.operator import get_template_values, remove
from splin.plugins._library import rename_usages
from splin.types import (
    isIndentedBlock,
    isModule,
    isName,
    isReturn,
    isSimpleStatementLine,
    isSimpleString,
)


def report(path):
    return f"Use '{_checker(path.node)}()' instead of '{path.node.name.value}()'"


def include():
    return ['FunctionDef']


def filter(path):
    return isModule(path.parent.node) and bool(_checker(path.node))


def fix(path):
    name, checker = path.node.name.value, _checker(path.node)
    if name != checker:
        rename_usages(path, name, checker)
    remove(path)


def _returned(node):
    """The value of the only 'return' of the function."""
    body = node.body
    if not isIndentedBlock(body) or len(body.body) != 1:
        return None
    line = body.body[0]
    if not isSimpleStatementLine(line) or len(line.body) != 1 or not isReturn(line.body[0]):
        return None
    return line.body[0].value


def _checker(node):
    """'isName' for a function that only checks that the type is 'Name'."""
    params = node.params.params
    value = _returned(node)
    if node.decorators or len(params) != 1 or not value:
        return None
    param = params[0].name.value
    for text in ('type_of(__a) == __b', '__b(__a)'):
        values = get_template_values(value, text)
        if not values or getattr(values['__a'].value, 'value', None) != param:
            continue
        kind = values['__b']
        if not isSimpleString(kind) and not isName(kind):
            continue
        name = f'is{kind.evaluated_value}' if isSimpleString(kind) else kind.value
        return name if name.startswith('is') and hasattr(types, name) else None
    return None
