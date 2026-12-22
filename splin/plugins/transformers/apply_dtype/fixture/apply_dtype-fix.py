import torch
import transformers
from transformers import AutoModelForCausalLM as Model

model = Model.from_pretrained('a', dtype=torch.float16)
pipe = transformers.pipeline('text-generation', dtype='auto')
