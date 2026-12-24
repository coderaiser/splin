# types

## apply-union-operator

Use `|` instead of `Optional` and `Union` in annotations.

> This PEP proposes overloading the `|` operator on types to allow writing `Union[X, Y]` as `X | Y`
>
> (c) [Union types](https://peps.python.org/pep-0604/)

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

Declare the type parameter in the function, not with `TypeVar`.

> This PEP specifies an improved syntax for specifying type parameters within a generic class, function, or type alias.
>
> (c) [Type parameter syntax](https://peps.python.org/pep-0695/)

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

Use the `type` statement. An alias that the module uses as a value stays. A `type` alias can not be used in `isinstance()`, so check the aliases that other modules import.

> It also introduces a new statement for declaring type aliases.
>
> (c) [The type statement](https://peps.python.org/pep-0695/#generic-type-alias)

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

Annotations need no quotes.

> This PEP proposes a new and comprehensive third approach for representing and computing annotations. It adds a new internal mechanism for lazily computing annotations on demand
>
> (c) [Deferred evaluation of annotations](https://peps.python.org/pep-0649/)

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

Use the builtins and `collections.abc` instead of the aliases of `typing`.

> The redundant types are deprecated as of Python 3.9.
>
> (c) [Deprecated aliases](https://docs.python.org/3/library/typing.html#deprecated-aliases)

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

## apply-isinstance

> `isinstance()` also accepts a subclass, so the rule is off by default

### ❌ Incorrect

```py
if type(a) == int:
    pass
if type(a) is str:
    pass
if type(a) != list:
    pass
if type(a) is not dict:
    pass
```

### ✅ Correct

```py
if isinstance(a, int):
    pass
if isinstance(a, str):
    pass
if not isinstance(a, list):
    pass
if not isinstance(a, dict):
    pass
```

## remove-useless-conversion

> A value that already has the type needs no conversion

### ❌ Incorrect

```py
a = bool(x is None)
b = str('a')
c = int(1)
d = list(list(x))
if bool(x):
    pass
```

### ✅ Correct

```py
a = x is None
b = 'a'
c = 1
d = list(x)
if x:
    pass
```

## remove-double-negations

> `not not a` is `a` in a condition and `bool(a)` in other places

### ❌ Incorrect

```py
if not not a:
    pass
x = not not b
```

### ✅ Correct

```py
if a:
    pass
x = bool(b)
```
