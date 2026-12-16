# convert-equal-to-ok

> Use t.ok when you compare with True

## Example

### ❌ Incorrect

```py
t.equal(a, True)
```

### ✅ Correct

```py
t.ok(a)
```

## Disable

```toml
[rules]
"tapify/convert-equal-to-ok" = "off"
```
