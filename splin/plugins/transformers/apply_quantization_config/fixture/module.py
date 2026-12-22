import transformers

transformers.AutoModel.from_pretrained('a', load_in_8bit=True)
