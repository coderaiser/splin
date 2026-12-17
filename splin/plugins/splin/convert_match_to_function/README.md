# convert-match-to-function

> 'match' should be a function. The runner calls `match()`.

## Example

### ❌ Incorrect

```py
match = {'t.end()': is_last}
```

### ✅ Correct

```py
def match():
    return {'t.end()': is_last}
```

## Configuration

```toml
[rules]
"splin/convert-match-to-function" = "on"
```
