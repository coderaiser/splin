# apply-assertions-order

> Use the assertion before the other statements and 't.end()'

## Example

### ❌ Incorrect

```py
def f(t):
    t.equal(1, 1)
    cleanup()
    t.end()
```

### ✅ Correct

```py
def f(t):
    cleanup()
    t.equal(1, 1)
    t.end()
```

## Disable

```toml
[rules]
"tapify/apply-assertions-order" = "off"
```
