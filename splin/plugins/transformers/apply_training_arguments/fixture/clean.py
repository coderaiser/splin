from trl import SFTConfig
from transformers import TrainingArguments

SFTConfig(evaluation_strategy='epoch')
TrainingArguments('out', eval_strategy='epoch')
