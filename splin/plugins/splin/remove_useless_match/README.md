# remove-useless-match

> Avoid useless `match()`. A guard that always returns `True` never rejects anything, so the template does not need it.

The rule removes the entry. When no entry is left, it removes `match()`.

## Example

### ❌ Incorrect

```py
def match():
    return {
        't.end()': lambda variables, path: True,
        't.ok(__a)': is_ok,
    }
```

### ✅ Correct

```py
def match():
    return {
        't.ok(__a)': is_ok,
    }
```

## Configuration

```toml
[rules]
"splin/remove-useless-match" = "on"
```
