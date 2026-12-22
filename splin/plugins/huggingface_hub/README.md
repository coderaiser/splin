# huggingface_hub

## apply-token

> `use_auth_token` is removed in huggingface_hub 1.0.

See [huggingface_hub 1.0 migration guide](https://huggingface.co/docs/huggingface_hub/concepts/migration).

### ❌ Incorrect

```py
from huggingface_hub import snapshot_download

snapshot_download('a', use_auth_token=key)
```

### ✅ Correct

```py
from huggingface_hub import snapshot_download

snapshot_download('a', token=key)
```
