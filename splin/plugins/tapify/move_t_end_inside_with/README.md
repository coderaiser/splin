# move-t-end-inside-with

> Move 't.end()' inside the 'with' block

## Example

### ❌ Incorrect

```py
@test('a: b')
def _(t):
    with tempfile.TemporaryDirectory() as name:
        t.ok(name)
    t.end()
```

### ✅ Correct

```py
@test('a: b')
def _(t):
    with tempfile.TemporaryDirectory() as name:
        t.ok(name)
        t.end()
```

## Disable

```toml
[rules]
"tapify/move-t-end-inside-with" = "off"
```
