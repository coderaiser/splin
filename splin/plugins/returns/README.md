# returns

## apply-any

> Use `any()` instead of a `for` that returns a boolean.

### ❌ Incorrect

```py
for x in y:
    if x > 1:
        return True
return False
```

### ✅ Correct

```py
return any(x > 1 for x in y)
```

## simplify-boolean

> Return the condition instead of `True` and `False`.

### ❌ Incorrect

```py
if a == b:
    return True
return False
```

### ✅ Correct

```py
return a == b
```

## apply-all

> Use `all()` instead of a `for` that returns a boolean.

### ❌ Incorrect

```py
for x in y:
    if x > 1:
        return False
return True
```

### ✅ Correct

```py
return all(not x > 1 for x in y)
```

## remove-useless

> Remove `return` at the end of a function that returns no value.

### ❌ Incorrect

```py
def f():
    g()
    return None
```

### ✅ Correct

```py
def f():
    g()
```

## convert-from-break

> 'break' outside of a loop is a syntax error

### ❌ Incorrect

```py
def f(a):
    if a:
        break
    return False
```

### ✅ Correct

```py
def f(a):
    if a:
        return
    return False
```

## merge-with-next-sibling

> A value under a bare `return` is never returned

### ❌ Incorrect

```py
def f():
    return
    {'a': 1}


def g(a):
    return
    a + 1
```

### ✅ Correct

```py
def f():
    return {'a': 1}


def g(a):
    return a + 1
```
