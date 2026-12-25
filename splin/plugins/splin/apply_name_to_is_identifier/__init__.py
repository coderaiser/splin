from splin import template
from splin.types import isSimpleString

TEMPLATE = 'isName(__a, __b)'


def report(path):
    value = path.node.args[1].value.evaluated_value
    return f"Use `value='{value}'` instead of '{value}'"


def match():
    return {TEMPLATE: _is_positional_string}


def replace():
    return {TEMPLATE: _with_keyword}


def _is_positional_string(variables, _path):
    value = variables['__b']
    return not value.keyword and isSimpleString(value.value)


def _with_keyword(variables, _path):
    values = {name: argument.value for name, argument in variables.items()}
    return template('isName(__a, value=__b)', values)
