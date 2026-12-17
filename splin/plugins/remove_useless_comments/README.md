# remove-useless-comments

> Remove every comment, except the technical ones

Comments for tools stay: shebang and encoding lines, `noqa`, `type:`, `pragma`, `fmt:`, `isort:`, `pylint:`, `ty:`, `ruff:`, `pyright:`, `mypy:`, `pytype:`, `pyre-`, `flake8:`, `yapf:`, `autopep8:`, `nosec`, `splin-`.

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

### ✅ Correct: technical comments stay

```py
import os  # noqa: F401
x = 1  # type: ignore
```

## Configuration

The plugin is on by default. Turn it off:

```toml
[rules]
"remove-useless-comments" = "off"
```
