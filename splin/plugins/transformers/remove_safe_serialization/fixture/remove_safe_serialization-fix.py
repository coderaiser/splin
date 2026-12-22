import transformers

model.save_pretrained('out')
model.push_to_hub('a', private=True)
