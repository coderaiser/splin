# transformers

## apply-token

`use_auth_token` is deprecated, `token` does the same.

> The `use_auth_token` argument/parameter is deprecated in favor of `token` everywhere.
>
> (c) [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md)

### ❌ Incorrect

```py
from transformers import AutoModel, pipeline

model = AutoModel.from_pretrained('a', use_auth_token=True)
pipe = pipeline('text-generation', use_auth_token=key)
```

### ✅ Correct

```py
from transformers import AutoModel, pipeline

model = AutoModel.from_pretrained('a', token=True)
pipe = pipeline('text-generation', token=key)
```

## apply-dtype

`torch_dtype` is renamed to `dtype`. Needs transformers 4.56 or later.

See [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md).

### ❌ Incorrect

```py
import torch
import transformers
from transformers import AutoModelForCausalLM as Model

model = Model.from_pretrained('a', torch_dtype=torch.float16)
pipe = transformers.pipeline('text-generation', torch_dtype='auto')
```

### ✅ Correct

```py
import torch
import transformers
from transformers import AutoModelForCausalLM as Model

model = Model.from_pretrained('a', dtype=torch.float16)
pipe = transformers.pipeline('text-generation', dtype='auto')
```

## apply-quantization-config

`load_in_4bit` and `load_in_8bit` are removed in transformers 5.0.

> We drop support for two quantization arguments that have been deprecated for some time
>
> (c) [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md)

### ❌ Incorrect

```py
import torch
from transformers import AutoModelForCausalLM

model = AutoModelForCausalLM.from_pretrained(
    'a',
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.float16,
    device_map='auto',
)
other = AutoModelForCausalLM.from_pretrained('b', load_in_8bit=True)
```

### ✅ Correct

```py
import torch
from transformers import AutoModelForCausalLM, BitsAndBytesConfig

model = AutoModelForCausalLM.from_pretrained(
    'a',
    quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.float16),
    device_map='auto',
)
other = AutoModelForCausalLM.from_pretrained('b', quantization_config=BitsAndBytesConfig(load_in_8bit=True))
```

## apply-image-text-to-text

`AutoModelForVision2Seq` is removed in transformers 5.0. Needs transformers 4.46 or later.

> `AutoModelForVision2Seq` is removed in favor of `AutoModelForImageTextToText`
>
> (c) [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md)

### ❌ Incorrect

```py
import transformers
from transformers import AutoModelForVision2Seq, AutoProcessor

model = AutoModelForVision2Seq.from_pretrained('a')
other = transformers.AutoModelForVision2Seq.from_pretrained('b')
```

### ✅ Correct

```py
import transformers
from transformers import AutoModelForImageTextToText, AutoProcessor

model = AutoModelForImageTextToText.from_pretrained('a')
other = transformers.AutoModelForImageTextToText.from_pretrained('b')
```

## apply-training-arguments

`evaluation_strategy` is removed in 4.46, the other names in 5.0.

See [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md).

### ❌ Incorrect

```py
from transformers import TrainingArguments

args = TrainingArguments(
    'out',
    evaluation_strategy='epoch',
    no_cuda=True,
    per_gpu_train_batch_size=8,
)
```

### ✅ Correct

```py
from transformers import TrainingArguments

args = TrainingArguments(
    'out',
    eval_strategy='epoch',
    use_cpu=True,
    per_device_train_batch_size=8,
)
```

## apply-processing-class

`Trainer(tokenizer=)` is removed in transformers 5.0. Needs transformers 4.46 or later.

> `tokenizer` in initialization -> `processing_class`
>
> (c) [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md)

### ❌ Incorrect

```py
from transformers import Seq2SeqTrainer, Trainer

trainer = Trainer(model=model, tokenizer=tokenizer)
other = Seq2SeqTrainer(model=model, tokenizer=tokenizer)
```

### ✅ Correct

```py
from transformers import Seq2SeqTrainer, Trainer

trainer = Trainer(model=model, processing_class=tokenizer)
other = Seq2SeqTrainer(model=model, processing_class=tokenizer)
```

## remove-encode-plus

`encode_plus()` is deprecated in transformers 5.0. The rule checks objects with `tokenizer` in the name.

> The `encode_plus` method is deprecated in favor of the single `__call__` method.
>
> (c) [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md)

### ❌ Incorrect

```py
from transformers import AutoTokenizer

a = tokenizer.encode_plus(text, max_length=5)
b = self.tokenizer.encode_plus(text)
```

### ✅ Correct

```py
from transformers import AutoTokenizer

a = tokenizer(text, max_length=5)
b = self.tokenizer(text)
```

## remove-safe-serialization

`safe_serialization` is removed in transformers 5.0.

> The `safe_serialization` parameter has been removed from all `save_pretrained` and `push_to_hub` methods.
>
> (c) [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md)

### ❌ Incorrect

```py
import transformers

model.save_pretrained('out', safe_serialization=True)
model.push_to_hub('a', safe_serialization=True, private=True)
```

### ✅ Correct

```py
import transformers

model.save_pretrained('out')
model.push_to_hub('a', private=True)
```
