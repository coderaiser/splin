import transformers
from transformers import AutoModelForImageTextToText, AutoProcessor

model = AutoModelForImageTextToText.from_pretrained('a')
other = transformers.AutoModelForImageTextToText.from_pretrained('b')
