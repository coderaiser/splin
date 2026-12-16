# switch-expected-with-result

> Put "result" before "expected"

## Example

### ❌ Incorrect

```py
t.equal(expected, a)
t.equal(expected, a, "message")
```

### ✅ Correct

```py
t.equal(a, expected)
t.equal(a, expected, "message")
```

## Disable

```toml
[rules]
"tapify/switch-expected-with-result" = "off"
```
