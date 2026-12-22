# errors

## remove-useless-try

> Remove a `try` that only raises the error again.

See [Handling exceptions](https://docs.python.org/3/tutorial/errors.html#handling-exceptions).

### ❌ Incorrect

```py
try:
    a()
except E:
    raise


def f():
    # why
    try:
        b()
        c()
    except (A, B):
        raise
    except:
        raise
```

### ✅ Correct

```py
a()


def f():
    # why
    b()
    c()
```

## apply-suppress

> Use `suppress()` to ignore an error.

See [contextlib.suppress](https://docs.python.org/3/library/contextlib.html#contextlib.suppress).

### ❌ Incorrect

```py
"""doc"""

from __future__ import annotations

try:
    a()
except OSError:
    pass


def f():
    try:
        b()
        c()
    except (KeyError, ValueError):
        pass
```

### ✅ Correct

```py
"""doc"""

from __future__ import annotations
from contextlib import suppress

with suppress(OSError):
    a()


def f():
    with suppress(KeyError, ValueError):
        b()
        c()
```

## apply-cause

> Say that the new error is caused by the caught one.

See [Exception chaining](https://peps.python.org/pep-3134/).

### ❌ Incorrect

```py
try:
    a()
except KeyError:
    raise ValueError('x')

try:
    a()
except (KeyError, IndexError) as e:
    if b:
        raise ValueError('y')
```

### ✅ Correct

```py
try:
    a()
except KeyError as error:
    raise ValueError('x') from error

try:
    a()
except (KeyError, IndexError) as e:
    if b:
        raise ValueError('y') from e
```
