# shorten-path-get

> Shorten `path.get()`: it takes a dotted path.

## Example

### ❌ Incorrect

```py
block = path.get('body').get('body')
```

### ✅ Correct

```py
block = path.get('body.body')
```

## Configuration

```toml
[rules]
"splin/shorten-path-get" = "on"
```
