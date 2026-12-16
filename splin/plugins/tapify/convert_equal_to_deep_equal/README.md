# convert-equal-to-deep-equal

> Use t.deep_equal for a list, a dict or a tuple

## Example

### ❌ Incorrect

```py
t.equal(a, [1])
t.equal({}, a, 'message')
t.equal(a, (1, 2))
```

### ✅ Correct

```py
t.deep_equal(a, [1])
t.deep_equal({}, a, 'message')
t.deep_equal(a, (1, 2))
```

## Disable

```toml
[rules]
"tapify/convert-equal-to-deep-equal" = "off"
```
