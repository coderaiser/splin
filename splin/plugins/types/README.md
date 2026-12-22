# types

## apply-union-operator

> Use `|` instead of `Optional` and `Union` in annotations.

See [Union types](https://peps.python.org/pep-0604/).

### ❌ Incorrect

```py
from typing import Optional, Union


def f(a: Optional[int], b: Union[int, str]) -> Optional[list[int]]:
    pass
```

### ✅ Correct

```py
from typing import Optional, Union


def f(a: int | None, b: int | str) -> list[int] | None:
    pass
```
