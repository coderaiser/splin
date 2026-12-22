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

## apply-type-alias

> Use the `type` statement. An alias that the module uses as a value stays. A `type` alias can not be used in `isinstance()`, so check the aliases that other modules import.

See [The type statement](https://peps.python.org/pep-0695/#generic-type-alias).

### ❌ Incorrect

```py
from typing import TypeAlias

# id
Id: TypeAlias = int | str


def f(a: Id) -> list[Id]:
    pass
```

### ✅ Correct

```py
from typing import TypeAlias

# id
type Id = int | str


def f(a: Id) -> list[Id]:
    pass
```

## remove-useless-quotes

> Annotations need no quotes.

See [Deferred evaluation of annotations](https://peps.python.org/pep-0649/).

### ❌ Incorrect

```py
class Node:
    def parent(self, other: 'Node') -> "list[Node]":
        pass
```

### ✅ Correct

```py
class Node:
    def parent(self, other: Node) -> list[Node]:
        pass
```

## remove-typing-aliases

> Use the builtins and `collections.abc` instead of the aliases of `typing`.

See [Deprecated aliases](https://docs.python.org/3/library/typing.html#deprecated-aliases).

### ❌ Incorrect

```py
from typing import Any, List, Dict, Callable


def f(a: List[int], b: Dict[str, Any], c: Callable) -> List[int]:
    return List


from typing import Set

x: Set[int]
```

### ✅ Correct

```py
from typing import Any
from collections.abc import Callable


def f(a: list[int], b: dict[str, Any], c: Callable) -> list[int]:
    return list


x: set[int]
```
