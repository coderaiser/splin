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

## apply-amp-grad-scaler

`torch.cuda.amp.GradScaler` is deprecated.

> `torch.cuda.amp.GradScaler(args...)` is deprecated. Please use `torch.amp.GradScaler("cuda", args...)` instead.
>
> (c) [PyTorch AMP](https://docs.pytorch.org/docs/2.16/amp.html)

### ❌ Incorrect

```py
from torch.cuda.amp import GradScaler

scaler = GradScaler()
```

### ✅ Correct

```py
from torch.amp import GradScaler

scaler = GradScaler('cuda')
```

## apply-outer

`torch.ger` is deprecated.

See [PyTorch deprecations](https://github.com/pytorch/pytorch/issues/55953).

### ❌ Incorrect

```py
import torch

torch.ger(a, b)
```

### ✅ Correct

```py
import torch

torch.outer(a, b)
```

## apply-linalg-cholesky

`torch.cholesky` is removed in PyTorch 2.14. The rule does not change calls with `upper`.

> Remove the deprecated `torch.cholesky()` and `Tensor.cholesky()` APIs.
>
> (c) [PyTorch 2.14 release notes](https://github.com/pytorch/pytorch/releases/tag/v2.14.0)

### ❌ Incorrect

```py
import torch

torch.cholesky(a)
```

### ✅ Correct

```py
import torch

torch.linalg.cholesky(a)
```

## apply-linalg-qr

`torch.qr` is removed in PyTorch 2.14. The `some` argument is `mode` now.

> Remove the deprecated `torch.qr()` and `Tensor.qr()` APIs.
>
> (c) [PyTorch 2.14 release notes](https://github.com/pytorch/pytorch/releases/tag/v2.14.0)

### ❌ Incorrect

```py
import torch

q, r = torch.qr(a, some=False)
```

### ✅ Correct

```py
import torch

q, r = torch.linalg.qr(a, mode='complete')
```

## apply-linalg-solve

`torch.solve` is removed. The arguments of `torch.linalg.solve` have the opposite order.

See [TorchFix, TOR001](https://pypi.org/project/torchfix).

### ❌ Incorrect

```py
import torch

x = torch.solve(b, a).solution
```

### ✅ Correct

```py
import torch

x = torch.linalg.solve(a, b)
```

## apply-multi-dot

`torch.chain_matmul` is deprecated.

> `torch.chain_matmul()` is deprecated and will be removed in a future PyTorch release. Use `torch.linalg.multi_dot()` instead, which accepts a list of two or more tensors rather than multiple arguments.
>
> (c) [PyTorch docs](https://docs.pytorch.org/docs/2.14/generated/torch.chain_matmul.html)

### ❌ Incorrect

```py
import torch

torch.chain_matmul(a, b, c)
```

### ✅ Correct

```py
import torch

torch.linalg.multi_dot([a, b, c])
```

## apply-clip-grad-norm

`torch.nn.utils.clip_grad_norm` is deprecated.

> This method is now deprecated in favor of `torch.nn.utils.clip_grad_norm_()`.
>
> (c) [PyTorch docs](https://docs.pytorch.org/docs/2.14/generated/torch.nn.utils.clip_grad_norm.html)

### ❌ Incorrect

```py
import torch

torch.nn.utils.clip_grad_norm(p, 1.0)
```

### ✅ Correct

```py
import torch

torch.nn.utils.clip_grad_norm_(p, 1.0)
```

## apply-meshgrid-indexing

The default of `indexing` in `torch.meshgrid` will change. `indexing='ij'` keeps the current behavior.

> In the future `torch.meshgrid` will transition to `indexing='xy'` as the default.
>
> (c) [PyTorch docs](https://docs.pytorch.org/docs/2.16/generated/torch.meshgrid.html)

### ❌ Incorrect

```py
import torch

torch.meshgrid(x, y)
```

### ✅ Correct

```py
import torch

torch.meshgrid(x, y, indexing='ij')
```
