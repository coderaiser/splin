from splin.plugins.conditions import (
    apply_chain_comparison,
    apply_comparison_order,
    apply_in,
    apply_match,
    convert_equal_to_strict_equal,
    merge_if_statements,
    merge_if_with_else,
    merge_isinstance,
    remove_boolean,
    remove_constant,
    remove_duplicate_case,
    remove_empty,
    remove_useless_else,
    remove_zero,
    simplify,
    simplify_ternary,
)

name = 'conditions'

rules = {
    'merge-if-statements': merge_if_statements,
    'remove-useless-else': remove_useless_else,
    'merge-if-with-else': merge_if_with_else,
    'simplify': simplify,
    'remove-constant': remove_constant,
    'apply-comparison-order': apply_comparison_order,
    'remove-boolean': remove_boolean,
    'remove-zero': remove_zero,
    'convert-equal-to-strict-equal': convert_equal_to_strict_equal,
    'apply-in': apply_in,
    'apply-chain-comparison': apply_chain_comparison,
    'merge-isinstance': merge_isinstance,
    'apply-match': apply_match,
    'simplify-ternary': simplify_ternary,
    'remove-duplicate-case': remove_duplicate_case,
    'remove-empty': remove_empty,
}
