# logical-expressions

## simplify

> `a or a` is `a`, and `a and b or a and c` is `a and (b or c)`

### ❌ Incorrect

```py
x = a or a
y = b and b
z = a and b or a and c
```

### ✅ Correct

```py
x = a
y = b
z = a and (b or c)
```

## remove-duplicates

> In a condition `a and b and a` is `a and b`

### ❌ Incorrect

```py
if a and b and a:
    f()
while a or b or a or b:
    f()
```

### ✅ Correct

```py
if a and b:
    f()
while a or b:
    f()
```

## convert-bitwise-to-logical

> A `not` operand of `|` or `&` in a condition shows a mistake

### ❌ Incorrect

```py
if a | (not b):
    f()
if a & (not b):
    f()
```

### ✅ Correct

```py
if a or not b:
    f()
if a and not b:
    f()
```
