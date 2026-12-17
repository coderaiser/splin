# add-path-arg-to-fix

> Add the `path` argument to `fix()` when it uses `path`: the runner calls it with the path of the node.

## Example

### ❌ Incorrect

```py
def fix():
    path.remove()
```

```py
fix = lambda: remove(path)
```

### ✅ Correct

```py
def fix(path):
    path.remove()
```

```py
fix = lambda path: remove(path)
```

The rule does not report these cases:

```py
def fix():
    return os.path.join(self.path)
```

```py
def fix():
    path = get()
    path.remove()
```

An attribute (`self.path`), a keyword argument (`f(path=1)`) or a local binding of `path` is not a use of the argument.

## Configuration

```toml
[rules]
"splin/add-path-arg-to-fix" = "on"
```
