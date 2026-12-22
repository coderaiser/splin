from splin.plugins.returns import apply_all, apply_any, simplify_boolean

name = 'returns'

rules = {
    'apply-any': apply_any,
    'simplify-boolean': simplify_boolean,
    'apply-all': apply_all,
}
