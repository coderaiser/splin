from splin import template
from splin.operator import createTypeChecker

COMPARE_OR_COMPARE = 'compare(__a, __b) or compare(__a, __c)'
ANY_OR_COMPARE = 'compare_any(__a, __b) or compare(__a, __c)'


def report():
    return "Use 'compare_any()' instead of 'or' with 'compare()'"


def match():
    return {ANY_OR_COMPARE: _has_list}


def replace():
    return {
        COMPARE_OR_COMPARE: 'compare_any(__a, [__b, __c])',
        ANY_OR_COMPARE: _append,
    }


def _append(variables, _path):
    items = [element.value for element in variables['__b'].value.elements]
    return template('compare_any(__a, [__items, __c])', {**variables, '__items': items})


_has_list = createTypeChecker(
    [
        '-: __b.value -> !List',
        '+: __b.value.elements -> +',
    ]
)
