from splin.plugins.huggingface_hub import (
    apply_get_token,
    apply_token,
    apply_update_repo_settings,
    remove_useless_download_arguments,
)

name = 'huggingface_hub'
library = 'huggingface_hub'

rules = {
    'apply-token': apply_token,
    'remove-useless-download-arguments': remove_useless_download_arguments,
    'apply-get-token': apply_get_token,
    'apply-update-repo-settings': apply_update_repo_settings,
}
