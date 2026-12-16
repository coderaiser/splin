# splin

Rules for the code of splin.

## Rules

- ❌ [remove-comments](#remove-comments)

## Configuration

The rules of this plugin are off by default. Turn one on:

```toml
plugins = ["splin"]

[rules]
"splin/remove-comments" = "on"
```

## remove-comments

> Remove every comment

### ❌ Incorrect

```py
# header
x = 1  # trailing
```

### ✅ Correct

```py
x = 1
```
