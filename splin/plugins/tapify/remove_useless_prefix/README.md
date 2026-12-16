# remove-useless-prefix

> Remove the useless 'tapify.' prefix

## Example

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

## Disable

```toml
[rules]
"tapify/remove-useless-prefix" = "off"
```
