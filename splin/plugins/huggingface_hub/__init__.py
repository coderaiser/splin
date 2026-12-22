from splin.plugins.huggingface_hub import (
    apply_token,
)

name = 'huggingface_hub'

rules = {
    'apply-token': apply_token,
}
