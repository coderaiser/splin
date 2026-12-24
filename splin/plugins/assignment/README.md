# assignment

## convert-to-augmented

> `x = x + 1` is `x += 1` for a number or a string

### ❌ Incorrect

```py
x = 0
x = x + 1
x = x - 2
x = x * 3
x = x ** 2
s = 'a'
s = s + 'b'
```

### ✅ Correct

```py
x = 0
x += 1
x -= 2
x *= 3
x **= 2
s = 'a'
s += 'b'
```
