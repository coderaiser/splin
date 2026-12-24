from splin.plugins.returns import (
    apply_all,
    apply_any,
    convert_from_break,
    remove_useless,
    simplify_boolean,
)

name = 'returns'

rules = {
    'apply-any': apply_any,
    'simplify-boolean': simplify_boolean,
    'remove-useless': remove_useless,
    'apply-all': apply_all,
    'convert-from-break': convert_from_break,
}
