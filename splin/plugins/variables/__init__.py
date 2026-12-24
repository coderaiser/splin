from splin.plugins.variables import (
    remove_unused,
    remove_unused_expressions,
    remove_useless,
    remove_useless_append,
    remove_useless_duplicate,
    remove_useless_rename,
    reuse_duplicate_init,
)

name = 'variables'

rules = {
    'remove-useless': remove_useless,
    'remove-useless-duplicate': remove_useless_duplicate,
    'reuse-duplicate-init': reuse_duplicate_init,
    'remove-useless-rename': remove_useless_rename,
    'remove-unused': remove_unused,
    'remove-unused-expressions': remove_unused_expressions,
    'remove-useless-append': remove_useless_append,
}
