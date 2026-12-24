from splin.plugins.types import (
    apply_isinstance,
    apply_type_alias,
    apply_type_parameters,
    apply_union_operator,
    remove_double_negations,
    remove_typing_aliases,
    remove_useless_conversion,
    remove_useless_quotes,
)

name = 'types'

rules = {
    'apply-union-operator': apply_union_operator,
    'apply-type-parameters': apply_type_parameters,
    'apply-type-alias': apply_type_alias,
    'remove-useless-quotes': remove_useless_quotes,
    'remove-typing-aliases': remove_typing_aliases,
    'apply-isinstance': apply_isinstance,
    'remove-useless-conversion': remove_useless_conversion,
    'remove-double-negations': remove_double_negations,
}
