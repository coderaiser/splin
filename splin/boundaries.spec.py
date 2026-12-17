import ast

from tapify import test

from splin._sources import ROOT, module_of, sources

ALLOWED = {
    "": {"babel", "operator", "runner"},
    "__main__": {"cli"},
    "babel": set(),
    "cli": {"", "babel", "config", "exit_codes", "formatter", "runner"},
    "config": set(),
    "formatter": set(),
    "formatters": {"formatter"},
    "compare": {"babel"},
    "exit_codes": set(),
    "loader": set(),
    "operator": {"babel", "compare"},
    "plugins": {"", "operator", "types"},
    "runner": {"babel", "compare", "traverser", "loader", "operator"},
    "test": {""},
    "traverser": set(),
    "types": {"babel"},
}


def _edges(path):
    found = []
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.Import):
            found += [(alias.name, None) for alias in node.names]
        if isinstance(node, ast.ImportFrom) and node.level == 0:
            found += [(node.module, alias.name) for alias in node.names]
    return found


def _target(module, name):
    parts = module.split(".")
    if parts[0] != "splin":
        return None
    if len(parts) == 1:
        known = (ROOT / name).is_dir() or (ROOT / f"{name}.py").is_file()
        return (name if known else ""), len(parts) - 1
    return parts[1], len(parts) - 2


def _problems():
    found = []
    for path in sources(specs=False):
        own = module_of(path)
        for module, name in _edges(path):
            if module.split(".")[0] == "libcst" and own != "babel":
                found.append(f"{path.name}: imports {module}")
            target = _target(module, name)
            if target is None:
                continue
            target, depth = target
            if target != own and target not in ALLOWED[own]:
                found.append(f"{path.name}: {own or 'root'} imports {target or 'root'}")
            if target != own and depth > 0:
                found.append(f"{path.name}: imports a private file of {target}")
    return found


@test("boundaries: every import follows the table of layers")
def _(t):
    result = _problems()
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test("boundaries: the root binds no type helper and no types")
def _(t):
    tree = ast.parse((ROOT / "__init__.py").read_text())
    names = {
        alias.asname or alias.name
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
        for alias in node.names
    }
    result = sorted(n for n in names if n.startswith("is_") or n == "types")
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test("boundaries: no file or directory splin/splin exists")
def _(t):
    t.not_ok((ROOT / "splin.py").exists() or (ROOT / "splin").exists())
    t.end()
