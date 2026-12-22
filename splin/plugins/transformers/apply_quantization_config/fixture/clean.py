from unsloth import FastLanguageModel
from transformers import AutoModel
from transformers.models.auto import AutoProcessor

FastLanguageModel.from_pretrained('a', load_in_4bit=True)
AutoModel.from_pretrained('a', load_in_4bit=False)
AutoModel.from_pretrained('a', load_in_4bit=True, quantization_config=config)
AutoProcessor.from_pretrained('a', load_in_4bit=True)
