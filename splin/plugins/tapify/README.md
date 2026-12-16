# tapify

Rules for tapify test files.

## Rules

- ✅ [add-t-end](#add-t-end)
- ✅ [apply-assertions-order](#apply-assertions-order)
- ✅ [apply-dedent](#apply-dedent)
- ✅ [convert-deep-equal-to-equal](#convert-deep-equal-to-equal)
- ✅ [convert-equal-to-deep-equal](#convert-equal-to-deep-equal)
- ✅ [convert-equal-to-not-ok](#convert-equal-to-not-ok)
- ✅ [convert-equal-to-ok](#convert-equal-to-ok)
- ✅ [convert-no-error-to-not-ok](#convert-no-error-to-not-ok)
- ✅ [convert-ok-to-not-ok](#convert-ok-to-not-ok)
- ✅ [extract-result-from-assertion](#extract-result-from-assertion)
- ✅ [remove-default-messages](#remove-default-messages)
- ✅ [remove-only](#remove-only)
- ✅ [remove-skip](#remove-skip)
- ✅ [remove-useless-condition](#remove-useless-condition)
- ✅ [remove-useless-prefix](#remove-useless-prefix)
- ✅ [remove-useless-t-end](#remove-useless-t-end)
- ✅ [switch-expected-with-result](#switch-expected-with-result)

## Configuration

The default config turns the plugin on for `*.spec.py` files:

```toml
[match]
"*.spec.py" = { "tapify" = "on" }
```

## add-t-end
> Add the missing 't.end()'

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

## apply-assertions-order
> Use the assertion before the other statements and 't.end()'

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

## apply-dedent
> Remove the useless 'dedent'

### ❌ Incorrect

```py
x = dedent('abc')
```

### ✅ Correct

```py
x = 'abc'
```

## convert-deep-equal-to-equal
> Use t.equal when you compare with a primitive

### ❌ Incorrect

```py
t.deep_equal(a, 5)
t.deep_equal(a, 'x', 'message')
t.deep_equal(a, None)
```

### ✅ Correct

```py
t.equal(a, 5)
t.equal(a, 'x', 'message')
t.equal(a, None)
```

## convert-equal-to-deep-equal
> Use t.deep_equal for a list, a dict or a tuple

### ❌ Incorrect

```py
t.equal(a, [1])
t.equal({}, a, 'message')
t.equal(a, (1, 2))
```

### ✅ Correct

```py
t.deep_equal(a, [1])
t.deep_equal({}, a, 'message')
t.deep_equal(a, (1, 2))
```

## convert-equal-to-not-ok
> Use t.not_ok when you compare with None, False or an empty string

### ❌ Incorrect

```py
t.equal(a, None)
t.equal(a, False)
t.equal(a, "")
t.equal(a, '')
```

### ✅ Correct

```py
t.not_ok(a)
t.not_ok(a)
t.not_ok(a)
t.not_ok(a)
```

## convert-equal-to-ok
> Use t.ok when you compare with True

### ❌ Incorrect

```py
t.equal(a, True)
```

### ✅ Correct

```py
t.ok(a)
```

## convert-no-error-to-not-ok
> Use t.not_ok instead of t.no_error

### ❌ Incorrect

```py
t.no_error(error)
```

### ✅ Correct

```py
t.not_ok(error)
```

## convert-ok-to-not-ok
> Use t.not_ok when you check a negation

### ❌ Incorrect

```py
t.ok(not a)
t.ok(a == None)
```

### ✅ Correct

```py
t.not_ok(a)
t.not_ok(a)
```

## extract-result-from-assertion
> Extract the inline expression from the assertion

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

## remove-default-messages
> Do not pass a default message to an operator

### ❌ Incorrect

```py
t.ok(a, 'should be truthy')
t.equal(a, b, "should equal")
t.not_match(a, b, 'should not match')
```

### ✅ Correct

```py
t.ok(a)
t.equal(a, b)
t.not_match(a, b)
```

## remove-only
> Remove test.only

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

## remove-skip
> Remove test.skip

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

## remove-useless-condition
> Remove a useless condition

### ❌ Incorrect

```py
t.ok(a != None)
t.not_ok(a == None)
t.ok(a != False)
t.not_ok(a == False)
```

### ✅ Correct

```py
t.ok(a)
t.not_ok(a)
t.ok(a)
t.not_ok(a)
```

## remove-useless-prefix
> Remove the useless 'tapify.' prefix

### ❌ Incorrect

```py
import tapify


@tapify.test('a: b')
def _(t):
    t.end()
```

### ✅ Correct

```py
from tapify import test


@test('a: b')
def _(t):
    t.end()
```

## remove-useless-t-end
> Avoid useless 't.end()'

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

## switch-expected-with-result
> Put "result" before "expected"

### ❌ Incorrect

```py
t.equal(expected, a)
t.equal(expected, a, "message")
```

### ✅ Correct

```py
t.equal(a, expected)
t.equal(a, expected, "message")
```
