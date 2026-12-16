# remove-useless-t-end

> Avoid useless 't.end()'

## Example

### ❌ Incorrect

```py
def f(t):
    t.equal(1, 1)
    t.end()
    t.end()
```

### ✅ Correct

```py
def f(t):
    t.equal(1, 1)
    t.end()
```

## Disable

```toml
[rules]
"tapify/remove-useless-t-end" = "off"
```
