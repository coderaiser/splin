from diffusers import DiffusionPipeline
from transformers import AutoConfig

DiffusionPipeline.from_pretrained('a', torch_dtype='auto')
AutoConfig.update(torch_dtype='auto')
