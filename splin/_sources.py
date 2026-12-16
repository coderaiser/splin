from pathlib import Path

ROOT = Path(__file__).parent


def sources(*, specs):
    return sorted(
        path
        for path in ROOT.rglob("*.py")
        if "fixture" not in path.parts
        and path.name.endswith(".spec.py") == specs
        and path.name != "_sources.py"
    )


def module_of(path):
    parts = path.relative_to(ROOT).parts
    return parts[0].removesuffix(".py") if len(parts) > 1 or path.name != "__init__.py" else ""
