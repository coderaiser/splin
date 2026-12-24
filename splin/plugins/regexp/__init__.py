from splin.plugins.regexp import (
    apply_ends_with,
    apply_starts_with,
    remove_duplicates_from_character_class,
    remove_useless_escape,
    remove_useless_group,
    remove_useless_regexp,
)

name = 'regexp'

rules = {
    'apply-starts-with': apply_starts_with,
    'apply-ends-with': apply_ends_with,
    'remove-useless-regexp': remove_useless_regexp,
    'remove-duplicates-from-character-class': remove_duplicates_from_character_class,
    'remove-useless-group': remove_useless_group,
    'remove-useless-escape': remove_useless_escape,
}
