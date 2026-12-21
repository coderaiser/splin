# apply-insert-after

> Use `insert_after(path, node)` from `splin.operator`: the path has no `insert_after()` method. Import it when the file does not do it yet.

## Example

### ❌ Incorrect

```py
def fix(path):
    path.insert_after(node)
```

### ✅ Correct

```py
from splin.operator import insert_after


def fix(path):
    insert_after(path, node)
```

## Configuration

```toml
[rules]
"splin/apply-insert-after" = "on"
```
