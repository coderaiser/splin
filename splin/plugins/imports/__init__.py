from splin.plugins.imports import (
    apply_all,
    declare,
    merge_duplicate_imports,
    remove_unused,
    remove_useless_alias,
)

name = 'imports'

rules = {
    'apply-all': apply_all,
    'merge-duplicate-imports': merge_duplicate_imports,
    'remove-unused': remove_unused,
    'remove-useless-alias': remove_useless_alias,
    'declare': declare,
}
