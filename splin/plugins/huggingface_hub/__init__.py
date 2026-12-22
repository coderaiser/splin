from splin.plugins.huggingface_hub import (
    apply_token,
    remove_useless_download_arguments,
)

name = 'huggingface_hub'

rules = {
    'apply-token': apply_token,
    'remove-useless-download-arguments': remove_useless_download_arguments,
}
