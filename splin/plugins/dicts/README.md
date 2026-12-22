# dicts

## apply-get

> Use `get()`, when the value is known to be a dict.

See [dict.get](https://docs.python.org/3/library/stdtypes.html#dict.get).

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
