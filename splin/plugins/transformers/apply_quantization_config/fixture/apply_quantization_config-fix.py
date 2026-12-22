import torch
from transformers import AutoModelForCausalLM, BitsAndBytesConfig

model = AutoModelForCausalLM.from_pretrained(
    'a',
    quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.float16),
    device_map='auto',
)
other = AutoModelForCausalLM.from_pretrained('b', quantization_config=BitsAndBytesConfig(load_in_8bit=True))
