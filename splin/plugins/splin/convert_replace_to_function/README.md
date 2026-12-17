# convert-replace-to-function

> 'replace' should be a function. The runner calls `replace()`.

## Example

### ❌ Incorrect

```py
replace = {'t.end()': 'x'}
```

### ✅ Correct

```py
def replace():
    return {'t.end()': 'x'}
```

## Configuration

```toml
[rules]
"splin/convert-replace-to-function" = "on"
```
