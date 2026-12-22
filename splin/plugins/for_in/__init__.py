from splin.plugins.for_in import (
    apply_comprehension,
    apply_entries,
    apply_sorted,
    apply_sum,
    apply_unpacking,
    apply_zip,
    for_entries,
    for_length,
    for_n,
    from_while,
    remove_useless,
    remove_useless_array_from,
    remove_useless_comprehension,
    remove_useless_keys,
    remove_useless_variables,
)

name = 'for-in'

rules = {
    'apply-entries': apply_entries,
    'apply-unpacking': apply_unpacking,
    'for-entries': for_entries,
    'for-length': for_length,
    'for-n': for_n,
    'from-while': from_while,
    'remove-useless': remove_useless,
    'remove-useless-array-from': remove_useless_array_from,
    'remove-useless-variables': remove_useless_variables,
    'apply-comprehension': apply_comprehension,
    'apply-zip': apply_zip,
    'remove-useless-keys': remove_useless_keys,
    'remove-useless-comprehension': remove_useless_comprehension,
    'apply-sorted': apply_sorted,
    'apply-sum': apply_sum,
}
