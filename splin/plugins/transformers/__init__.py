from splin.plugins.transformers import (
    apply_dtype,
    apply_quantization_config,
    apply_token,
)

name = 'transformers'

rules = {
    'apply-token': apply_token,
    'apply-dtype': apply_dtype,
    'apply-quantization-config': apply_quantization_config,
}
