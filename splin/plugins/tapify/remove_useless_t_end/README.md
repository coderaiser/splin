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

A trailing `t.end()` is also useless when a `with` block right before it already
ends with its own `t.end()`:

### ❌ Incorrect

```py
def _(t):
    with open(name) as f:
        t.ok(f)
        t.end()
    t.end()
```

### ✅ Correct

```py
def _(t):
    with open(name) as f:
        t.ok(f)
        t.end()
```

## Disable

```toml
[rules]
"tapify/remove-useless-t-end" = "off"
```
