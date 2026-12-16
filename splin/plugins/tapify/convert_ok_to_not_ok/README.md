# convert-ok-to-not-ok

> Use t.not_ok when you check a negation

## Example

### ❌ Incorrect

```py
t.ok(not a)
t.ok(a == None)
```

### ✅ Correct

```py
t.not_ok(a)
t.not_ok(a)
```

## Disable

```toml
[rules]
"tapify/convert-ok-to-not-ok" = "off"
```
