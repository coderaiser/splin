# check-match

> Check that every template of `match()` is in `replace()`. A guard for a template that `replace()` lacks never runs.

## Example

### ❌ Incorrect

```py
def match():
    return {'t.end()': is_last}


def replace():
    return {'t.equal(__a)': transform}
```

### ✅ Correct

```py
def match():
    return {'t.end()': is_last}


def replace():
    return {'t.end()': transform}
```

## Configuration

```toml
[rules]
"splin/check-match" = "on"
```
