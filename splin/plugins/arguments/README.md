# arguments

## remove-unused

> Remove an argument that the function never reads, and the same argument of each call

The rule works only when it can see every call, so the function is one of these:

- a function with a name that starts with `_`, at the module level;
- a function inside another function.

The argument goes away from the definition and from each call. The rule leaves the function when:

- it has a decorator, or it is a method or a lambda;
- the name is used in another way than a call (`callbacks = [_run]`), or in a string, as in `__all__`;
- a call has a keyword argument or a star argument (`_run(1, x=2)`, `_run(*items)`);
- there is no call at all;
- the function calls `locals()`, `vars()`, `eval()` or `exec()`;
- the parameter is a keyword-only one, `*args` or `**kwargs`.

### ❌ Incorrect

```py
def _run(first, second):
    return second


_run(1, 2)
```

### ✅ Correct

```py
def _run(second):
    return second


_run(2)
```

The argument goes away even when it computes something, as in `_run(save())`. When a file needs that, for example a test of the evaluation itself, turn the rule off for it with `[match]` in `.splin.toml`:

```toml
[match]
"test_assertrewrite.py" = { "arguments/remove-unused" = "off" }
```

## remove-useless

> Remove arguments that a local function can not take.

### ❌ Incorrect

```py
def f(a):
    pass

f(x, y)
```

### ✅ Correct

```py
def f(a):
    pass

f(x)
```

## apply-none-default

A default is made once and shared by all calls. A parameter named as a cache stays.

> The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes.
>
> (c) [Default argument values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)

### ❌ Incorrect

```py
def f(a=[], b: dict = {}):
    """doc"""
    return a, b


class A:
    def g(self, *, c=set()):
        return c
```

### ✅ Correct

```py
def f(a=None, b: dict | None = None):
    """doc"""
    if a is None:
        a = []
    if b is None:
        b = {}
    return a, b


class A:
    def g(self, *, c=None):
        if c is None:
            c = set()
        return c
```

## remove-duplicate

> Python does not accept two parameters with one name

### ❌ Incorrect

```py
def f(a, b, a):
    pass
```

### ✅ Correct

```py
def f(a, b):
    pass
```
