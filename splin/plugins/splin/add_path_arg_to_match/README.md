# add-path-arg-to-match

> Add `variables` and `path` arguments to the functions of `match()` and `replace()`: the runner calls them with both.

## Example

### ❌ Incorrect

```py
def match():
    return {'t.end()': lambda variables: True}
```

### ✅ Correct

```py
def match():
    return {'t.end()': lambda variables, path: True}
```

## Configuration

```toml
[rules]
"splin/add-path-arg-to-match" = "on"
```
