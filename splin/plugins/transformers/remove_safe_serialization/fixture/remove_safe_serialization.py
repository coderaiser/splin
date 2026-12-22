import transformers

model.save_pretrained('out', safe_serialization=True)
model.push_to_hub('a', safe_serialization=True, private=True)
