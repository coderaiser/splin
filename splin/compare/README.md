# compare

Match a node with a template, as `@putout/compare` does. `splin.operator` exports `compare(path, template)` and `get_template_values(path, template)`.

```py
from splin.operator import compare, get_template_values

compare(path, "f(__a)")  # True or False
get_template_values(path, "f(__a)")  # {"__a": <node>} or None
```

`compare_any(path, templates)` gives `True` when the node matches at least one of the templates:

```py
compare_any(path, ["const __a = __b", "let __a = __b"])
```

The first argument is a path, a node or a source string, as in `@putout/compare`: `compare("f(1)", "f(__a)")`.

A template is an expression or a statement. Spaces, comments and blank lines do not count.

## Placeholders

A name that starts with `__` is a placeholder. It matches any node and gives it:

| Template | Matches | Gives |
| --- | --- | --- |
| `__a` | any node | the node |
| `__args` | any count of call arguments | the list of arguments |
| `__body` | any count of statements | the list of statements |
| `*__a` | a star parameter, `*args` | the parameter |
| `**__b` | a double-star parameter, `**kwargs` | the parameter |

`__args` and `__body` can be followed by more arguments or statements, and the list is as long as the rest allows.

## Star parameters

`*__a` and `**__b` are separate from `__args`, and work in `def`, `async def` and `lambda`:

```py
get_template_values(path, "def f(*__a):\n    __body")  # def f(*args), def f(*args: int)
get_template_values(path, "lambda *__a, **__b: 1")  # lambda *a, **k: 1
```

`*__a` does not match a function with no star parameter, a bare `*`, as in `def f(*, a)`, or a `**kwargs` parameter.

A template with no star parameter cannot say "no star parameter": `def f():` also matches `def f(*args)`. It still rejects positional parameters, `**kwargs` and keyword-only parameters. To skip functions with a star parameter, put a `*__a` template in `exclude()` of an Includer:

```py
def include():
    return ["def filter():\n    __body"]


def exclude():
    return ["def filter(*__a):\n    __body"]
```
