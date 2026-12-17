# remove-skip

> Remove "test.skip"

## Example

### ❌ Incorrect

```py
@test.skip('a: b')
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
"tapify/remove-skip" = "off"
```
