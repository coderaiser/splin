# convert-ok-to-pass

> Use 't.pass_()' instead of 't.ok()'

## Example

### ❌ Incorrect

```py
t.ok(True)
```

### ✅ Correct

```py
t.pass_()
```

## Disable

```toml
[rules]
"tapify/convert-ok-to-pass" = "off"
```
