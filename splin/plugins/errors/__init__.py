from splin.plugins.errors import (
    apply_cause,
    apply_not_implemented_error,
    apply_suppress,
    remove_useless_raise_name,
    remove_useless_try,
)

name = 'errors'

rules = {
    'remove-useless-raise-name': remove_useless_raise_name,
    'apply-not-implemented-error': apply_not_implemented_error,
    'remove-useless-try': remove_useless_try,
    'apply-suppress': apply_suppress,
    'apply-cause': apply_cause,
}
