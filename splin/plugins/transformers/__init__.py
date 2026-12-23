from splin.plugins.transformers import (
    apply_dtype,
    apply_image_text_to_text,
    apply_processing_class,
    apply_quantization_config,
    apply_token,
    apply_training_arguments,
    remove_encode_plus,
    remove_safe_serialization,
)

name = 'transformers'
library = 'transformers'

rules = {
    'apply-token': apply_token,
    'apply-dtype': apply_dtype,
    'apply-quantization-config': apply_quantization_config,
    'apply-image-text-to-text': apply_image_text_to_text,
    'apply-training-arguments': apply_training_arguments,
    'apply-processing-class': apply_processing_class,
    'remove-encode-plus': remove_encode_plus,
    'remove-safe-serialization': remove_safe_serialization,
}
