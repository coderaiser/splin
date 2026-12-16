# tapify

Rules for tapify test files.

## Rules

- ✅ [switch-expected-with-result](#switch-expected-with-result)

## Configuration

```py
from splin import splin
from splin.plugins import tapify

code, places = splin(source, plugins=[tapify])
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
