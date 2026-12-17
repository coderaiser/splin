# add-push-arg

> Add the `push` argument to `traverse()` when it uses `push`: the runner passes it by keyword.

## Example

### ❌ Incorrect

```py
def traverse():
    def visit(path):
        push(path)

    return {'Call': visit}
```

### ✅ Correct

```py
def traverse(*, push):
    def visit(path):
        push(path)

    return {'Call': visit}
```

## Configuration

```toml
[rules]
"splin/add-push-arg" = "on"
```
