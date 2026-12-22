from splin.operator import get_binding
from splin.types import is_name


def report():
    return 'Remove useless comprehension'


COMPREHENSIONS = {'[__a for __a in __b]': 'list', '{__a for __a in __b}': 'set'}


def _guard(call):
    return lambda variables, path: is_name(variables['__a']) and not get_binding(path, call)


def match():
    return {template: _guard(call) for template, call in COMPREHENSIONS.items()}


def replace():
    return {template: f'{call}(__b)' for template, call in COMPREHENSIONS.items()}
