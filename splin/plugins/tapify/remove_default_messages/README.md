# remove-default-messages

> Do not pass a default message to an operator

## Example

### ❌ Incorrect

```py
t.ok(a, 'should be truthy')
t.equal(a, b, "should equal")
t.not_match(a, b, 'should not match')
```

### ✅ Correct

```py
t.ok(a)
t.equal(a, b)
t.not_match(a, b)
```

## Disable

```toml
[rules]
"tapify/remove-default-messages" = "off"
```
