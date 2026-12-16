# apply-dedent

> Remove the useless 'dedent'

## Example

### ❌ Incorrect

```py
x = dedent('abc')
```

### ✅ Correct

```py
x = 'abc'
```

## Disable

```toml
[rules]
"tapify/apply-dedent" = "off"
```
