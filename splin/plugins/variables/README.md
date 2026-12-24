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

## remove-unused

> Remove a local variable that the function never reads

The rule works on `name = value` in the body of a function, when `name` is not read anywhere in that function, nested functions included. A value that can not have effects (a string, a number, a name) goes away with the variable. Any other value stays as a statement: `value = compute()` becomes `compute()`. A body that stays empty gets `pass`.

The variable stays when:

- the function has `global` or `nonlocal` for it, `x += 1` for it, or `del` of it;
- the function calls `locals()`, `vars()`, `eval()` or `exec()`;
- the name starts with `_`, as `_unused` or `_`: it says that nobody reads it;
- the assignment is at the module level or in a class body;
- the target is a tuple, there are several targets (`a = b = 1`), or the target has an annotation;
- the assignment shares a line with another statement (`x = 1; run()`).

Unused imports and arguments are not touched.

### Example

### ❌ Incorrect

```py
def run():
    count = 1
    value = compute()
    return 2
```

### ✅ Correct

```py
def run():
    compute()
    return 2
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

## remove-unused-expressions

The result of a comparison, a name or a number on its own line is thrown away.

> Expression statements are used (mostly interactively) to compute and write a value, or (usually) to call a procedure
>
> (c) [Expression statements](https://docs.python.org/3/reference/simple_stmts.html#expression-statements)

### ❌ Incorrect

```py
a == 1
b
x = 1
42
```

### ✅ Correct

```py
x = 1
```

## remove-useless-append

> An append to a local list that nothing reads has no effect

### ❌ Incorrect

```py
def get(x):
    a = []
    b = []
    a.append(1)
    b.append(x)
    return b
```

### ✅ Correct

```py
def get(x):
    a = []
    b = []
    b.append(x)
    return b
```
