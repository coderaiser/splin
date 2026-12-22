# for-in

## remove-useless-variables

> Unpack in the `for` itself

The rule works when the first line of the loop unpacks the loop variable, and nothing else reads or changes it.

### ❌ Incorrect

```py
for a in b:
    c, d = a
    f(c, d)
```

### ✅ Correct

```py
for c, d in b:
    f(c, d)
```

## remove-useless

> Remove a loop over one item. A loop with `break`, `continue` or `else` stays.

### ❌ Incorrect

```py
for a in ['hello']:
    print(a)
```

### ✅ Correct

```py
a = 'hello'
print(a)
```
