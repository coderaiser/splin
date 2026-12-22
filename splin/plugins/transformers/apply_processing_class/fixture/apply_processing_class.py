from transformers import Seq2SeqTrainer, Trainer

trainer = Trainer(model=model, tokenizer=tokenizer)
other = Seq2SeqTrainer(model=model, tokenizer=tokenizer)
