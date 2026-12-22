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
