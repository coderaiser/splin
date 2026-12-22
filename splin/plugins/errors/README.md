# errors

## remove-useless-try

Remove a `try` that only raises the error again.

> If you need to determine whether an exception was raised but don't intend to handle it, a simpler form of the `raise` statement allows you to re-raise the exception
>
> (c) [Handling exceptions](https://docs.python.org/3/tutorial/errors.html#handling-exceptions)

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

Use `suppress()` to ignore an error.

> Return a context manager that suppresses any of the specified exceptions if they occur in the body of a `with` statement
>
> (c) [contextlib.suppress](https://docs.python.org/3/library/contextlib.html#contextlib.suppress)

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

Say that the new error is caused by the caught one.

> A new `raise ... from` statement sets the `__cause__` attribute.
>
> (c) [Exception chaining](https://peps.python.org/pep-3134/)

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

## apply-not-implemented-error

`NotImplemented` is not an exception.

### ❌ Incorrect

```py
def f():
    raise NotImplemented


def g():
    raise NotImplemented('g')
```

### ✅ Correct

```py
def f():
    raise NotImplementedError


def g():
    raise NotImplementedError('g')
```

## remove-useless-raise-name

A bare `raise` keeps the traceback as it is.

### ❌ Incorrect

```py
try:
    a()
except E as error:
    log(error)
    raise error
```

### ✅ Correct

```py
try:
    a()
except E as error:
    log(error)
    raise
```
