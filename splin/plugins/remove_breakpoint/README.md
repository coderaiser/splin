# remove-breakpoint

> Remove leftover breakpoint calls

The rule removes `breakpoint()`, `pdb.set_trace()` and `ipdb.set_trace()` when the call stands on its own line. A body that stays empty gets `pass`. A call that is a part of an expression, like `value = breakpoint()`, stays.

## Example

### ❌ Incorrect

```py
def run():
    breakpoint()
    pdb.set_trace()
    return 1
```

### ✅ Correct

```py
def run():
    return 1
```

To use it, add `remove_breakpoint` to `plugins` in `.splin.toml`.
