from pathlib import Path


def _is_hidden(found, root):
    return any(
        part.startswith(".") or part == "__pycache__" for part in found.relative_to(root).parts
    )


def _expand(argument):
    path = Path(argument)
    if path.is_dir():
        return sorted(found for found in path.rglob("*.py") if not _is_hidden(found, path))
    if path.is_file():
        return [path]
    return sorted(Path().glob(argument))


def get_files(arguments):
    files = []
    for argument in arguments:
        for path in _expand(argument):
            if path not in files:
                files.append(path)
    return files
