from pathlib import Path


def _expand(argument):
    path = Path(argument)
    if path.is_dir():
        return sorted(path.rglob("*.py"))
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
