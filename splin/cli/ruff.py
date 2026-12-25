import tomllib

NAMES = ('ruff.toml', '.ruff.toml')


def _has_section(path):
    try:
        data = tomllib.loads(path.read_text(encoding='utf-8'))
    except OSError, ValueError:
        return False
    return 'ruff' in data.get('tool', {})


def has_ruff_config(directory):
    return any(
        any((parent / name).is_file() for name in NAMES) or _has_section(parent / 'pyproject.toml')
        for parent in (directory, *directory.parents)
    )
