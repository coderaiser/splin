# add-args

> Argument 't' is missing

## Example

### ❌ Incorrect

```py
@test('a: b')
def _():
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
"tapify/add-args" = "off"
```
