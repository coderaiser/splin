# extract-result-from-assertion

> Extract the inline expression from the assertion

## Example

### ❌ Incorrect

```py
def f(t):
    t.equal(g(1), 2)
    t.deep_equal(a, [1, 2])
    t.end()
```

### ✅ Correct

```py
def f(t):
    result = g(1)
    t.equal(result, 2)
    expected = [1, 2]
    t.deep_equal(a, expected)
    t.end()
```

## Disable

```toml
[rules]
"tapify/extract-result-from-assertion" = "off"
```
