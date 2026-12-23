from splin.plugins.numpy import (
    apply_builtin_types,
    apply_constants,
    apply_isin,
    apply_reductions,
    apply_trapezoid,
    apply_vstack,
)

name = 'numpy'
library = 'numpy'

rules = {
    'apply-trapezoid': apply_trapezoid,
    'apply-vstack': apply_vstack,
    'apply-reductions': apply_reductions,
    'apply-constants': apply_constants,
    'apply-builtin-types': apply_builtin_types,
    'apply-isin': apply_isin,
}
