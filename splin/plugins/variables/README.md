# variables

## remove-useless

> Inline a variable that is used once, right after it is set

The rule works inside a function: `x = value` is followed by `return x` or `y = x`, and nothing else reads or changes `x`. A function that calls `locals`, `vars`, `eval` or `exec` is left as it is.

### ❌ Incorrect

```py
def f():
    x = g()
    return x
```

### ✅ Correct

```py
def f():
    return g()
```
