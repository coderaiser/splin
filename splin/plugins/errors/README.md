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
