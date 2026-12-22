from huggingface_hub import HfApi

api.update_repo_visibility('a')
api.update_repo_visibility('a', True, private=True)
