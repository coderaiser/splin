# dicts

## apply-get

Use `get()`, when the value is known to be a dict.

> Return the value for `key` if `key` is in the dictionary, else `default`.
>
> (c) [dict.get](https://docs.python.org/3/library/stdtypes.html#dict.get)

### ❌ Incorrect

```py
def f(d: dict, k):
    e = {'a': 1}
    x = d[k] if k in d else None
    y = e['a'] if 'a' in e else x
```

### ✅ Correct

```py
def f(d: dict, k):
    e = {'a': 1}
    x = d.get(k, None)
    y = e.get('a', x)
```

## remove-duplicate-keys

Only the last value of a key stays in a dict.

> later values replace values already set by earlier items and unpackings.
>
> (c) [Dictionary displays](https://docs.python.org/3/reference/expressions.html#dictionary-displays)

### ❌ Incorrect

```py
x = {'a': 1, 'b': 2, 'a': 3}
y = {1: a, 1: b}
```

### ✅ Correct

```py
x = {'b': 2, 'a': 3}
y = {1: b}
```
