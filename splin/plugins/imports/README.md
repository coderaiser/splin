# imports

## remove-unused

> Remove an import that nothing reads

The rule works on every name of `import` and `from ... import`. A name is unused when the scope of the import (the module, or the function that has the import) has no read of it. A name that stands in a string counts as a read, so `__all__ = ['x']` and `'x.Type'` keep the import.

When every name of a statement is unused, the statement goes away. When some names stay, only the unused ones go.

The import stays when:

- it is `from __future__ import ...`, or `from x import *`;
- a line of the statement has `# noqa`, also inside of parentheses;
- it is inside of `try`, `except`, `else` or `finally`: it checks that a module is there, or falls back;
- it is `import x as x` or `from y import x as x`, the usual way to re-export;
- the file has a comment `# ruff: noqa`, `# flake8: noqa` (with no codes, or with `F401`) or `# pyright: reportUnusedImport=false`;
- it is in a body of a class;
- the file is `__init__.py`, where imports are re-exports. The default config turns the plugin off for it with `match`.

### ❌ Incorrect

```py
import os
from sys import argv, path

print(argv)
```

### ✅ Correct

```py
from sys import argv

print(argv)
```

## apply-all

> List the public names of a package in `__all__`. It is on only for `__init__.py`. The public names are relative imports, `x as x`, and the `def`, `class` and variables of the module with no `_` at the start. A module with `import *`, or with an `__all__` that is not a list of strings, is left as it is.

### ❌ Incorrect

```py
from .circle import Circle as Circle
```

### ✅ Correct

```py
from .circle import Circle


__all__ = [
    'Circle',
]
```

## merge-duplicate-imports

> Merge `from` imports of one module that stand together. Imports with comments or parentheses are left as they are, and `as` imports are not merged, as isort keeps them apart.

### ❌ Incorrect

```py
from a import b
from a import c
```

### ✅ Correct

```py
from a import b, c
```

An import inside `if` with `else` stays: it is one of two definitions of the name, and other modules can import it.

## remove-useless-alias

> Remove `x as x` when the file reads `x`. With no read it is a re-export, and it stays.

### ❌ Incorrect

```py
import os as os

os.getcwd()
```

### ✅ Correct

```py
import os

os.getcwd()
```

## declare

Add the missing import of a well known name of the standard library.

> Python code in one module gains access to the code in another module by the process of importing it.
>
> (c) [The import system](https://docs.python.org/3/reference/import.html)

### ❌ Incorrect

```py
"""doc"""

from __future__ import annotations

os.getcwd()
Path('.')
```

### ✅ Correct

```py
"""doc"""

from __future__ import annotations
from pathlib import Path
import os

os.getcwd()
Path('.')
```
