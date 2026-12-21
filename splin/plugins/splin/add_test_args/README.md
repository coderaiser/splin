# add-test-args

> Add the `t` argument to a test when it uses `t`: tapify passes it to the function.

## Example

### ❌ Incorrect

```py
@test('sum')
def _():
    t.end()
```

### ✅ Correct

```py
@test('sum')
def _(t):
    t.end()
```

## Configuration

```toml
[rules]
"splin/add-test-args" = "on"
```
