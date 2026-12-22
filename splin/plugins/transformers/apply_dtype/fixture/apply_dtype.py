import torch
import transformers
from transformers import AutoModelForCausalLM as Model

model = Model.from_pretrained('a', torch_dtype=torch.float16)
pipe = transformers.pipeline('text-generation', torch_dtype='auto')
