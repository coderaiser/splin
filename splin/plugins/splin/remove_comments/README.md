# remove-comments

> Remove every comment. The rule is off by default.

## Example

### ❌ Incorrect

```py
# header
x = 1  # trailing
# standalone
y = 2
```

### ✅ Correct

```py
x = 1
y = 2
```

## Configuration

```toml
[rules]
"splin/remove-comments" = "on"
```
