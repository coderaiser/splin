import transformers

transformers.AutoModel.from_pretrained('a', quantization_config=transformers.BitsAndBytesConfig(load_in_8bit=True))
