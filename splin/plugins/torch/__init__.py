from splin.plugins.torch import (
    apply_amp_autocast,
    apply_amp_grad_scaler,
    apply_outer,
)

name = 'torch'

rules = {
    'apply-amp-autocast': apply_amp_autocast,
    'apply-amp-grad-scaler': apply_amp_grad_scaler,
    'apply-outer': apply_outer,
}
