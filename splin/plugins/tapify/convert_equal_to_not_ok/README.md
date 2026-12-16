# convert-equal-to-not-ok

> Use t.not_ok when you compare with None, False or an empty string

## Example

### ❌ Incorrect

```py
t.equal(a, None)
t.equal(a, False)
t.equal(a, "")
t.equal(a, '')
```

### ✅ Correct

```py
t.not_ok(a)
t.not_ok(a)
t.not_ok(a)
t.not_ok(a)
```

## Disable

```toml
[rules]
"tapify/convert-equal-to-not-ok" = "off"
```
