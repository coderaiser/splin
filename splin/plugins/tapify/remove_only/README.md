# remove-only

> Remove 'test.only'

## Example

### ❌ Incorrect

```py
@test.only('a: b')
def _(t):
    t.end()
```

### ✅ Correct

```py
@test('a: b')
def _(t):
    t.end()
```

## Disable

```toml
[rules]
"tapify/remove-only" = "off"
```
