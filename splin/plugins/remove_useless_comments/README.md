# remove-useless-comments

> Remove every comment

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

The plugin is on by default. Turn it off:

```toml
[rules]
"remove-useless-comments" = "off"
```
