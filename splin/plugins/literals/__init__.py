from splin.plugins.literals import (
    apply_literal,
    remove_duplicate_elements,
    remove_useless_spread,
)

name = 'literals'

rules = {
    'apply-literal': apply_literal,
    'remove-useless-spread': remove_useless_spread,
    'remove-duplicate-elements': remove_duplicate_elements,
}
