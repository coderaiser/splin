import transformers
from transformers import AutoModelForVision2Seq, AutoProcessor

model = AutoModelForVision2Seq.from_pretrained('a')
other = transformers.AutoModelForVision2Seq.from_pretrained('b')
