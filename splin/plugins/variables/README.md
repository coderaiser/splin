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

## remove-useless-duplicate

> Remove the assignment of a parameter to itself.

### ❌ Incorrect

```py
def f(a):
    a = a
    return a
```

### ✅ Correct

```py
def f(a):
    return a
```

## reuse-duplicate-init

> Reuse the value of `len`, `abs`, `bool` or `isinstance` of the line above.

### ❌ Incorrect

```py
def f(xs):
    a = len(xs)
    b = len(xs)
```

### ✅ Correct

```py
def f(xs):
    a = len(xs)
    b = a
```

## remove-useless-rename

> Do not give a second name to a parameter.

### ❌ Incorrect

```py
def f(a):
    b = a
    g(b)
    return b.c
```

### ✅ Correct

```py
def f(a):
    g(a)
    return a.c
```
