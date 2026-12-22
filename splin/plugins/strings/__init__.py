from splin.plugins.strings import (
    apply_f_string,
    apply_in,
    apply_negative_index,
    apply_starts_with,
    remove_useless_escape,
)

name = 'strings'

rules = {
    'apply-f-string': apply_f_string,
    'apply-starts-with': apply_starts_with,
    'apply-in': apply_in,
    'remove-useless-escape': remove_useless_escape,
    'apply-negative-index': apply_negative_index,
}
