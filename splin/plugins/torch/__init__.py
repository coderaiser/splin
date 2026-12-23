from splin.plugins.torch import (
    apply_amp_autocast,
    apply_amp_grad_scaler,
    apply_clip_grad_norm,
    apply_linalg_cholesky,
    apply_linalg_qr,
    apply_linalg_solve,
    apply_meshgrid_indexing,
    apply_multi_dot,
    apply_outer,
)

name = 'torch'
library = 'torch'

rules = {
    'apply-amp-autocast': apply_amp_autocast,
    'apply-amp-grad-scaler': apply_amp_grad_scaler,
    'apply-outer': apply_outer,
    'apply-linalg-cholesky': apply_linalg_cholesky,
    'apply-linalg-qr': apply_linalg_qr,
    'apply-linalg-solve': apply_linalg_solve,
    'apply-multi-dot': apply_multi_dot,
    'apply-clip-grad-norm': apply_clip_grad_norm,
    'apply-meshgrid-indexing': apply_meshgrid_indexing,
}
