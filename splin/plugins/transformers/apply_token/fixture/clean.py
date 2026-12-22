from transformers import AutoModel

AutoModel.from_pretrained('a', token=True)
AutoModel.from_pretrained('a', use_auth_token=True, token=True)
load(use_auth_token=True)
factory().load(use_auth_token=True)
