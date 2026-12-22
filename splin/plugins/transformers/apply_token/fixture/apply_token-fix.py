from transformers import AutoModel, pipeline

model = AutoModel.from_pretrained('a', token=True)
pipe = pipeline('text-generation', token=key)
