# merge-duplicate-functions

> Make a function that is the same as an earlier one an alias of it. Only module level functions with no decorators and more than one line.

### ❌ Incorrect

```py
def add(a, b):
    c = a + b
    return c


def plus(a, b):
    c = a + b
    return c
```

### ✅ Correct

```py
def add(a, b):
    c = a + b
    return c


plus = add
```
