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
