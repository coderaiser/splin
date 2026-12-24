# functions

## remove-useless-lambda

Pass the builtin itself.

> Lambda expressions (sometimes called lambda forms) are used to create anonymous functions.
>
> (c) [Lambdas](https://docs.python.org/3/reference/expressions.html#lambda)

### ❌ Incorrect

```py
a = map(lambda x: str(x), xs)
b = sorted(xs, key=lambda x: len(x))
```

### ✅ Correct

```py
a = map(str, xs)
b = sorted(xs, key=len)
```

## apply-cache

`cache` is `lru_cache(maxsize=None)`. The rule `imports/remove-unused` removes the old import.

### ❌ Incorrect

```py
import functools
from functools import lru_cache


@lru_cache(maxsize=None)
def f():
    pass


@functools.lru_cache(None)
def g():
    pass
```

### ✅ Correct

```py
import functools
from functools import lru_cache, cache


@cache
def f():
    pass


@functools.cache
def g():
    pass
```

## remove-iife

> `(lambda x: f(x))(value)` is `f(value)`

### ❌ Incorrect

```py
a = (lambda: f())()
b = (lambda x: f(x))(value)
c = (lambda x, y: g.h(x, y))(1, 2)
```

### ✅ Correct

```py
a = f()
b = f(value)
c = g.h(1, 2)
```

## remove-useless-map

> A `map()` that returns each item changes nothing

### ❌ Incorrect

```py
a = list(map(lambda x: x, items))
b = tuple(map(lambda x: x, items))
c = set(map(lambda x: x, items))
```

### ✅ Correct

```py
a = list(items)
b = tuple(items)
c = set(items)
```
