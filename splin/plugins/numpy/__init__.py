from splin.plugins.numpy import (
    apply_reductions,
    apply_trapezoid,
    apply_vstack,
)

name = 'numpy'

rules = {
    'apply-trapezoid': apply_trapezoid,
    'apply-vstack': apply_vstack,
    'apply-reductions': apply_reductions,
}
