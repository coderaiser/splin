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

## apply-type-parameters

> Declare the type parameter in the function, not with `TypeVar`.

See [Type parameter syntax](https://peps.python.org/pep-0695/).

### ❌ Incorrect

```py
from typing import TypeVar

T = TypeVar('T')
K = TypeVar('K')


def first(items: list[T], key: K) -> T:
    return items[0]


def last(items: list[T]) -> T:
    return items[-1]
```

### ✅ Correct

```py
from typing import TypeVar


def first[T, K](items: list[T], key: K) -> T:
    return items[0]


def last[T](items: list[T]) -> T:
    return items[-1]
```
