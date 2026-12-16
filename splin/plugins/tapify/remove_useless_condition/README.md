# remove-useless-condition

> Remove a useless condition

## Example

### ❌ Incorrect

```py
t.ok(a != None)
t.not_ok(a == None)
t.ok(a != False)
t.not_ok(a == False)
```

### ✅ Correct

```py
t.ok(a)
t.not_ok(a)
t.ok(a)
t.not_ok(a)
```

## Disable

```toml
[rules]
"tapify/remove-useless-condition" = "off"
```
