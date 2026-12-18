# add-path-arg-to-visitors

> Add the `path` argument to the visitors of `traverse()` when they use `path`: the runner calls them with the path of the node.

## Example

### ❌ Incorrect

```py
def traverse(*, push):
    return {'Call': lambda: print(path)}
```

```py
def traverse(*, push):
    def visit():
        push(path)

    return {'Call': visit}
```

```py
def traverse():
    return dict.fromkeys(TYPES, lambda: path.remove())
```

### ✅ Correct

```py
def traverse(*, push):
    return {'Call': lambda path: print(path)}
```

```py
def traverse(*, push):
    def visit(path):
        push(path)

    return {'Call': visit}
```

```py
def traverse():
    return dict.fromkeys(TYPES, lambda path: path.remove())
```

The rule checks a visitor that has no arguments. It does not report these cases:

```py
def traverse():
    return {'Call': lambda: self.path, 'Name': lambda path: path}
```

A visitor with arguments, a visitor that does not use `path`, an attribute (`self.path`) and a local binding of `path` are not reported.

## Configuration

```toml
[rules]
"splin/add-path-arg-to-visitors" = "on"
```
