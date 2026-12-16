# convert-no-error-to-not-ok

> Use t.not_ok instead of t.no_error

## Example

### ❌ Incorrect

```py
t.no_error(error)
```

### ✅ Correct

```py
t.not_ok(error)
```

## Disable

```toml
[rules]
"tapify/convert-no-error-to-not-ok" = "off"
```
