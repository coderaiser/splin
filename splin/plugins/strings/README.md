# strings

## apply-f-string

> Put the values in the string.

See [Formatted string literals](https://peps.python.org/pep-0498/).

### ❌ Incorrect

```py
a = 'hello {} and {}'.format(x, y.z)
b = "{{}} {}".format(x)
```

### ✅ Correct

```py
a = f'hello {x} and {y.z}'
b = f"{{}} {x}"
```

## apply-starts-with

> Only for a value that is known to be a string.

See [str.startswith](https://docs.python.org/3/library/stdtypes.html#str.startswith).

### ❌ Incorrect

```py
def f(s: str):
    a = s[:2] == 'ab'
    b = s[-2:] == 'cd'
    t = s.lower()
    return t[:1] != 'x'
```

### ✅ Correct

```py
def f(s: str):
    a = s.startswith('ab')
    b = s.endswith('cd')
    t = s.lower()
    return not t.startswith('x')
```
