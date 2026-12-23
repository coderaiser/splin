from splin.plugins.numpy import (
    apply_trapezoid,
    apply_vstack,
)

name = 'numpy'

rules = {
    'apply-trapezoid': apply_trapezoid,
    'apply-vstack': apply_vstack,
}
