from splin.plugins.errors import apply_suppress, remove_useless_try

name = 'errors'

rules = {
    'remove-useless-try': remove_useless_try,
    'apply-suppress': apply_suppress,
}
