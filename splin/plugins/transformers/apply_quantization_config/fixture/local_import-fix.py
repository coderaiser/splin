def load():
    from transformers import AutoModel, BitsAndBytesConfig

    return AutoModel.from_pretrained('a', quantization_config=BitsAndBytesConfig(load_in_8bit=True))
