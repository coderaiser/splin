# convert-deep-equal-to-equal

> Use t.equal when you compare with a primitive

## Example

### ❌ Incorrect

```py
t.deep_equal(a, 5)
t.deep_equal(a, 'x', 'message')
t.deep_equal(a, None)
```

### ✅ Correct

```py
t.equal(a, 5)
t.equal(a, 'x', 'message')
t.equal(a, None)
```

## Disable

```toml
[rules]
"tapify/convert-deep-equal-to-equal" = "off"
```
