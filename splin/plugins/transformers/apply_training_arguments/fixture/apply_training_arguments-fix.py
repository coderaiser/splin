from transformers import TrainingArguments

args = TrainingArguments(
    'out',
    eval_strategy='epoch',
    use_cpu=True,
    per_device_train_batch_size=8,
)
