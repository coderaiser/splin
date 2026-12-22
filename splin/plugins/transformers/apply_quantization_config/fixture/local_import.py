def load():
    from transformers import AutoModel

    return AutoModel.from_pretrained('a', load_in_8bit=True)
