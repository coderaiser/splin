from splin.plugins.torch import (
    apply_amp_autocast,
)

name = 'torch'

rules = {
    'apply-amp-autocast': apply_amp_autocast,
}
