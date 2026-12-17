# add-t-end

> 't.end()' is missing at the end of the test

## Example

### ❌ Incorrect

```py
@test("a: b")
def _(t):
    t.equal(1, 1)


@test.only("c: d", timeout=1)
def _(t):
    t.ok(1)
```

### ✅ Correct

```py
@test("a: b")
def _(t):
    t.equal(1, 1)
    t.end()


@test.only("c: d", timeout=1)
def _(t):
    t.ok(1)
    t.end()
```

## Disable

```toml
[rules]
"tapify/add-t-end" = "off"
```
