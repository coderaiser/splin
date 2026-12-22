from transformers import TrainingArguments

args = TrainingArguments(
    'out',
    evaluation_strategy='epoch',
    no_cuda=True,
    per_gpu_train_batch_size=8,
)
