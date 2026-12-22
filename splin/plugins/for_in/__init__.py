from splin.plugins.for_in import (
    for_length,
    for_n,
    remove_useless,
    remove_useless_variables,
)

name = 'for-in'

rules = {
    'for-length': for_length,
    'for-n': for_n,
    'remove-useless': remove_useless,
    'remove-useless-variables': remove_useless_variables,
}
