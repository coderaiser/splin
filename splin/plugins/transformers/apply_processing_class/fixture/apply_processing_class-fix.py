from transformers import Seq2SeqTrainer, Trainer

trainer = Trainer(model=model, processing_class=tokenizer)
other = Seq2SeqTrainer(model=model, processing_class=tokenizer)
