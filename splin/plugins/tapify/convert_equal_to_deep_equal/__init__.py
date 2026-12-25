from splin.operator import compare
from splin.plugins.tapify._guards import bound_value, is_collection
from splin.types import isName, type_of

REPLACEMENTS = {
    't.equal(__a, __b)': 't.deep_equal(__a, __b)',
    't.equal(__a, __b, __c)': 't.deep_equal(__a, __b, __c)',
    't.not_equal(__a, __b)': 't.not_deep_equal(__a, __b)',
    'equal(__a, __b)': 'deep_equal(__a, __b)',
}
DATES = ('datetime(__args)', 'date(__args)')


def report():
    return "Use 't.deep_equal()' when comparing Objects an Arrays"


def replace():
    return REPLACEMENTS


def match():
    return dict.fromkeys(REPLACEMENTS, _is_deep)


def _is_deep(variables, path):
    first, second = variables['__a'], variables['__b']
    if is_collection(first) or is_collection(second):
        return True
    if not isName(second.value):
        return False
    if _is_date(bound_value(path, first.value)):
        return True
    return _is_expected(path, second.value)


def _is_expected(path, name):
    value = bound_value(path, name)
    if value is None:
        return False
    if _is_date(value):
        return True
    if name.value != 'expected':
        return False
    return compare(value, 'bytes(__args)') or type_of(value) in ('List', 'Dict', 'Tuple')


def _is_date(value):
    return value is not None and any(compare(value, template) for template in DATES)
