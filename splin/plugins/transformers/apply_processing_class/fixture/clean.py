from transformers import pipeline

pipeline('text-generation', tokenizer=tokenizer)
