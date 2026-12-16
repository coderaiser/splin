# tapify

Rules for tapify test files.

## Rules

- ✅ [convert-deep-equal-to-equal](#convert-deep-equal-to-equal)
- ✅ [convert-equal-to-deep-equal](#convert-equal-to-deep-equal)
- ✅ [convert-equal-to-not-ok](#convert-equal-to-not-ok)
- ✅ [convert-equal-to-ok](#convert-equal-to-ok)
- ✅ [convert-no-error-to-not-ok](#convert-no-error-to-not-ok)
- ✅ [convert-ok-to-not-ok](#convert-ok-to-not-ok)
- ✅ [remove-default-messages](#remove-default-messages)
- ✅ [remove-only](#remove-only)
- ✅ [remove-skip](#remove-skip)
- ✅ [remove-useless-condition](#remove-useless-condition)
- ✅ [switch-expected-with-result](#switch-expected-with-result)

## Configuration

The default config turns the plugin on for `*.spec.py` files:

```toml
[match]
"*.spec.py" = { "tapify" = "on" }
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

## switch-expected-with-result

> Put "result" before "expected"

### ❌ Incorrect

```py
t.equal(expected, a)
```

### ✅ Correct

```py
t.equal(a, expected)
```
