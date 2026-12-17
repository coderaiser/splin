# convert-report-to-function

> 'report' should be a function. The runner calls `report()`.

## Example

### ❌ Incorrect

```py
report = 'Remove the comment'
```

### ✅ Correct

```py
def report():
    return 'Remove the comment'
```

## Configuration

```toml
[rules]
"splin/convert-report-to-function" = "on"
```
