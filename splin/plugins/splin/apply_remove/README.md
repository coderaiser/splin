# apply-remove

> Use `remove(path)` instead of `path.remove()`: the function from `splin.operator` works in the same way for all plugins.

The rule changes the call only. Import `remove` from `splin.operator` when the file does not do it yet.

## Example

### ❌ Incorrect

```py
def fix(path):
    path.remove()
```

### ✅ Correct

```py
from splin.operator import remove


def fix(path):
    remove(path)
```

## Not reported

A call with arguments, such as `items.remove(1)`, and a use of `path.remove` that is not a call.

## Configuration

```toml
[rules]
"splin/apply-remove" = "on"
```

`splin.operator` calls `path.remove()` in its own `remove()`, and the tests of the path call it too. Turn the rule off for these files:

```toml
[match]
"splin/operator/__init__.py" = { "splin/apply-remove" = "off" }
"splin/babel/__init__.spec.py" = { "splin/apply-remove" = "off" }
```
