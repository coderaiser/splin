# transformers

## apply-token

> `use_auth_token` is deprecated, `token` does the same.

See [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md).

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

> `torch_dtype` is renamed to `dtype`. Needs transformers 4.56 or later.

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

> `load_in_4bit` and `load_in_8bit` are removed in transformers 5.0.

See [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md).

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
