from splin import template, types
from splin.operator import extract, get_binding
from splin.types import isSimpleString


def report(path):
    kind = path.node.comparisons[0].comparator
    return f"Use '{_checker({'__b': kind})}()' to check the type"


def match():
    return {
        'type_of(__a) == __b': _is_checkable,
        'type_of(__a) != __b': _is_checkable,
        'babel.type_of(__a) == __b': _is_checkable,
        'babel.type_of(__a) != __b': _is_checkable,
    }


def replace():
    return {
        'type_of(__a) == __b': lambda variables, _path: template(
            f'{_checker(variables)}(__a)', variables
        ),
        'type_of(__a) != __b': lambda variables, _path: template(
            f'not {_checker(variables)}(__a)', variables
        ),
        'babel.type_of(__a) == __b': lambda variables, _path: template(
            f'{_checker(variables)}(__a)', variables
        ),
        'babel.type_of(__a) != __b': lambda variables, _path: template(
            f'not {_checker(variables)}(__a)', variables
        ),
    }


def _checker(variables):
    kind = variables['__b']
    if not isSimpleString(kind):
        return None
    name = f'is{extract(kind)}'
    return name if hasattr(types, name) else None


def _is_checkable(variables, path):
    """A local name as the checker would hide it."""
    name = _checker(variables)
    if not name:
        return False
    binding = get_binding(path, name)
    return not binding or binding.kind == 'module'
