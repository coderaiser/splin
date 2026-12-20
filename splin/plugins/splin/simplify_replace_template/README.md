# simplify-replace-template

> Simplify the replace template. The runner applies a template string, so a function that only returns one is not needed.

The rule works in the dict that `replace()` returns. A function that returns a plain string, in a lambda, becomes the string. A function that builds the string, or returns a node, stays.

## Example

### ❌ Incorrect

```py
def replace():
    return {
        't.end()': lambda variables, path: 'x()',
    }
```

### ✅ Correct

```py
def replace():
    return {
        't.end()': 'x()',
    }
```

## Configuration

```toml
[rules]
"splin/simplify-replace-template" = "on"
```
