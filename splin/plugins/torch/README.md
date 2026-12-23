# torch

## apply-amp-autocast

`torch.cuda.amp.autocast` and `torch.cpu.amp.autocast` are deprecated. The rule does not change positional arguments, because their order is not the same.

> `torch.cuda.amp.autocast(args...)` is deprecated. Please use `torch.amp.autocast("cuda", args...)` instead.
>
> (c) [PyTorch AMP](https://docs.pytorch.org/docs/2.16/amp.html)

### ❌ Incorrect

```py
from torch.cuda.amp import autocast

with autocast():
    pass
```

### ✅ Correct

```py
from torch.amp import autocast

with autocast('cuda'):
    pass
```
