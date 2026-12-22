from splin.plugins.for_in import for_length, remove_useless, remove_useless_variables

name = 'for-in'

rules = {
    'for-length': for_length,
    'remove-useless': remove_useless,
    'remove-useless-variables': remove_useless_variables,
}
