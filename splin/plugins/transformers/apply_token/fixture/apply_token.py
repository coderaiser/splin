from transformers import AutoModel, pipeline

model = AutoModel.from_pretrained('a', use_auth_token=True)
pipe = pipeline('text-generation', use_auth_token=key)
