from splin.plugins.logical_expressions import (
    remove_duplicates,
    simplify,
)

name = 'logical-expressions'

rules = {
    'simplify': simplify,
    'remove-duplicates': remove_duplicates,
}
