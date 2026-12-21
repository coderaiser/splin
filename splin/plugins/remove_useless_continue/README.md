# remove-useless-continue

> Remove `continue` that is the last statement of the body of a loop

The loop goes to the next iteration anyway. A body that stays empty gets `pass`. A `continue` in a branch, like `if skip: continue`, stays.

## Example

### ❌ Incorrect

```py
for item in items:
    run(item)
    continue
```

### ✅ Correct

```py
for item in items:
    run(item)
```

To use it, add `remove_useless_continue` to `plugins` in `.splin.toml`.
