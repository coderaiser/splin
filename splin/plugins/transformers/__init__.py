from splin.plugins.transformers import (
    apply_dtype,
    apply_image_text_to_text,
    apply_quantization_config,
    apply_token,
)

name = 'transformers'

rules = {
    'apply-token': apply_token,
    'apply-dtype': apply_dtype,
    'apply-quantization-config': apply_quantization_config,
    'apply-image-text-to-text': apply_image_text_to_text,
}
