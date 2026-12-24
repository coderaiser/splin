from splin.plugins.logical_expressions import (
    convert_bitwise_to_logical,
    remove_duplicates,
    simplify,
)

name = 'logical-expressions'

rules = {
    'simplify': simplify,
    'remove-duplicates': remove_duplicates,
    'convert-bitwise-to-logical': convert_bitwise_to_logical,
}
