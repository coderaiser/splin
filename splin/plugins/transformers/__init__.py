from splin.plugins.transformers import (
    apply_dtype,
    apply_token,
)

name = 'transformers'

rules = {
    'apply-token': apply_token,
    'apply-dtype': apply_dtype,
}
