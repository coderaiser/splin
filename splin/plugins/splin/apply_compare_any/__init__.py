from splin import template
from splin.types import is_list

COMPARE_OR_COMPARE = 'compare(__a, __b) or compare(__a, __c)'
ANY_OR_COMPARE = 'compare_any(__a, __b) or compare(__a, __c)'


def report():
    return "Use 'compare_any()' instead of 'or' with 'compare()'"


def _has_list(variables, _path):
    value = variables['__b'].value
    return is_list(value) and bool(value.elements)


def match():
    return {ANY_OR_COMPARE: _has_list}


def _append(variables, _path):
    items = [element.value for element in variables['__b'].value.elements]
    return template('compare_any(__a, [__items, __c])', {**variables, '__items': items})


def replace():
    return {
        COMPARE_OR_COMPARE: 'compare_any(__a, [__b, __c])',
        ANY_OR_COMPARE: _append,
    }
