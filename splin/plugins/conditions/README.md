# conditions

## merge-if-statements

> Merge an `if` that only holds another `if`, with no `else`.

### ❌ Incorrect

```py
if a:
    if b:
        c()
```

### ✅ Correct

```py
if a and b:
    c()
```

## remove-useless-else

> `else` is not needed after `return`, `raise`, `break` or `continue`.

### ❌ Incorrect

```py
if a:
    return 1
else:
    b()
```

### ✅ Correct

```py
if a:
    return 1
b()
```
