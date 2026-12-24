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
