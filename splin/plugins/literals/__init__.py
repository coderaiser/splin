from splin.plugins.literals import apply_literal, remove_useless_spread

name = 'literals'

rules = {
    'apply-literal': apply_literal,
    'remove-useless-spread': remove_useless_spread,
}
