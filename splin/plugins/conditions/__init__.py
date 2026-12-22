from splin.plugins.conditions import merge_if_statements, remove_useless_else

name = 'conditions'

rules = {
    'merge-if-statements': merge_if_statements,
    'remove-useless-else': remove_useless_else,
}
