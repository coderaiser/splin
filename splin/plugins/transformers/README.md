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
