# huggingface_hub

## apply-token

`use_auth_token` is removed in huggingface_hub 1.0.

> `use_auth_token` parameters have been removed from all methods. Please use `token` instead.
>
> (c) [huggingface_hub 1.0 migration guide](https://huggingface.co/docs/huggingface_hub/concepts/migration)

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

## remove-useless-download-arguments

`resume_download` and `local_dir_use_symlinks` are removed in huggingface_hub 1.0.

> `resume_download`, `force_filename`, and `local_dir_use_symlinks` parameters have been removed from `hf_hub_download` and `snapshot_download`.
>
> (c) [huggingface_hub 1.0 migration guide](https://huggingface.co/docs/huggingface_hub/concepts/migration)

### ❌ Incorrect

```py
import huggingface_hub
from huggingface_hub import hf_hub_download

hf_hub_download('a', 'b', resume_download=True)
huggingface_hub.snapshot_download('a', local_dir_use_symlinks=False, resume_download=True)
```

### ✅ Correct

```py
import huggingface_hub
from huggingface_hub import hf_hub_download

hf_hub_download('a', 'b')
huggingface_hub.snapshot_download('a')
```

## apply-get-token

`HfFolder` is removed in huggingface_hub 1.0.

> `HfFolder` was used to manage the user access token.
>
> (c) [huggingface_hub 1.0 migration guide](https://huggingface.co/docs/huggingface_hub/concepts/migration)

### ❌ Incorrect

```py
import os
from huggingface_hub import HfFolder

token = HfFolder.get_token()
other = HfFolder.get_token()
```

### ✅ Correct

```py
import os
from huggingface_hub import HfFolder, get_token

token = get_token()
other = get_token()
```

## apply-update-repo-settings

`update_repo_visibility()` is removed in huggingface_hub 1.0. The rule needs `private=`, because the default is not the same.

> `update_repo_visibility` method has been removed. Please use `update_repo_settings` instead.
>
> (c) [huggingface_hub 1.0 migration guide](https://huggingface.co/docs/huggingface_hub/concepts/migration)

### ❌ Incorrect

```py
from huggingface_hub import HfApi

api.update_repo_visibility('a', private=True)
```

### ✅ Correct

```py
from huggingface_hub import HfApi

api.update_repo_settings('a', private=True)
```
