# files

## apply-with

> `with` closes the file, also on an error.

See [The with statement](https://peps.python.org/pep-0343/).

### ❌ Incorrect

```py
def read(name):
    # open
    f = open(name)
    data = f.read()
    log(data)
    f.close()
    return data
```

### ✅ Correct

```py
def read(name):
    # open
    with open(name) as f:
        data = f.read()
        log(data)
    return data
```
