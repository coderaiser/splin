# add-path-arg-to-filter

> Add the `path` argument to `filter()`: the runner calls it with the path of the node.

## Example

### ❌ Incorrect

```py
def filter():
    return True
```

```py
filter = lambda: True
```

### ✅ Correct

```py
def filter(path):
    return True
```

```py
filter = lambda path: True
```

## Configuration

```toml
[rules]
"splin/add-path-arg-to-filter" = "on"
```
