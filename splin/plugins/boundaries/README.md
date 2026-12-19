# boundaries

> Keep every import inside the table of layers

A layer is a directory of the package, or `''` for the root. The table says which layers a layer may import. Other layers import a layer through its package, like `splin.compare`. A file inside the layer is private, unless the layer lists it as public. The plugin has no table of its own, so you can use it in any package. Give the table in `allowed`. A file does not know its layer, so give it in `layer`. The plugin is **not** a default plugin.

## Use

```py
from splin import splin
from splin.plugins import boundaries

options = {
    "package": "splin",
    "layer": "cli",
    "allowed": {"cli": {"", "runner"}, "runner": {"babel"}, "babel": set()},
    "external": {"libcst": ["babel"]},
    "public": {"runner": ["context"]},
    "calls": {"babel": ["print"]},
    "file": "state",
    "forbidden": {"cli.state": ["textual"]},
}
rules = {"boundaries": ["on", options]}
code, places = splin(source, fix=False, plugins=[boundaries], rules=rules)
```

Run it for every file of the package, and give each file its own `layer`. The spec `splin/boundaries.spec.py` of this repository does this. It keeps the table of splin and passes it in the options.

The CLI loads it with `--plugins boundaries`, but the config has no options for a rule yet. So there it has no `layer` and reports nothing.

## Options

| Option | |
|---|---|
| `layer` | the layer of the checked file; `''` is the root |
| `package` | the name of the package to check |
| `allowed` | layer → the layers it may import |
| `external` | library → the layers that may import it; `{}` for none |
| `public` | layer → the files of the layer that other layers may import; `{}` for none |
| `calls` | layer → the names the layer must not call, like `print`; only plain calls by name count |
| `file` | the name of the checked file below its layer, like `state`; the root has none |
| `forbidden` | `layer.file` → the modules that this file must not import, even from its own layer |

The plugin has no defaults. With no `layer`, it reports nothing. With a `layer`, a missing `package`, `allowed` or `external` is an error that names the option. `public`, `calls`, `file` and `forbidden` are optional. `forbidden` applies only when `file` is given. A module in `forbidden` or `external` stops its children too: `rich` stops `rich.text`.

## Example

### ❌ Incorrect

With `layer` `runner`:

```py
from splin.plugins import tapify
from splin.compare._table import Table
```

### ✅ Correct

```py
from splin.babel import parse
from splin.runner._place import Place
```

With `public` `{"compare": ["_table"]}`, the import of `splin.compare._table` is correct. A file is a name below the layer, like `splin.compare._table`. The layer itself does not need it.

A place has one message for the whole statement. Many problems join with `; `:

- `Layer "runner" must not import layer "plugins"`
- `Do not import a private file of "compare"`
- `Import "libcst" only inside: babel`
- `Do not import "curses"`, when `external` gives no layer for it
- `Layer "core" must not call "print"`
- `File "tui.state" must not import "textual"`

Relative imports and imports of other packages are not checked.
