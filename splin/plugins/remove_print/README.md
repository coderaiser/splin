# remove-print

## remove-print

> Remove `print()` statements. The rule is off by default

### ❌ Incorrect

```py
def f(a):
    print(a)
    return a
```

### ✅ Correct

```py
def f(a):
    return a
```
