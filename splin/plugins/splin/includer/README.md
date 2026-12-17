# includer

> Includer functions should return an array.

## Example

### ❌ Incorrect

```py
include = ['FunctionDef']


def filter(path):
    return True
```

### ✅ Correct

```py
def include():
    return ['FunctionDef']
```

## Configuration

```toml
[rules]
"splin/includer" = "on"
```
