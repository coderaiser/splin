from splin.plugins.arguments import (
    apply_none_default,
    remove_duplicate,
    remove_unused,
    remove_useless,
)

name = 'arguments'

rules = {
    'remove-unused': remove_unused,
    'remove-useless': remove_useless,
    'apply-none-default': apply_none_default,
    'remove-duplicate': remove_duplicate,
}
