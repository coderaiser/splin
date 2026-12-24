from splin.plugins.classes import (
    apply_dot_notation,
    apply_str_enum,
    apply_super,
    remove_unused_private_method,
    remove_useless_constructor,
    remove_useless_object,
)

name = 'classes'

rules = {
    'apply-super': apply_super,
    'remove-useless-object': remove_useless_object,
    'remove-useless-constructor': remove_useless_constructor,
    'apply-dot-notation': apply_dot_notation,
    'apply-str-enum': apply_str_enum,
    'remove-unused-private-method': remove_unused_private_method,
}
