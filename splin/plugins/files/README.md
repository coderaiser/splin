# files

## apply-with

`with` closes the file, also on an error.

> The `with` statement is used to wrap the execution of a block with methods defined by a context manager
>
> (c) [The with statement](https://peps.python.org/pep-0343/)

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
