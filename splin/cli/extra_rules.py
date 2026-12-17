import runpy
from pathlib import Path
from types import SimpleNamespace

SEPARATOR = ' -> '


class InvalidTransformError(Exception):
    pass


def _load_module(path):
    return SimpleNamespace(**runpy.run_path(str(path)))


def rules_dir_plugin(directory):
    paths = sorted(Path(directory).glob('*.py'))
    rules = {path.stem.replace('_', '-'): _load_module(path) for path in paths}
    return SimpleNamespace(name='rulesdir', rules=rules)


def transform_plugin(text):
    source, separator, target = text.partition(SEPARATOR)
    if not separator:
        raise InvalidTransformError(text)
    rule = SimpleNamespace(report=lambda: 'Transform', replace=lambda: {source: target})
    return SimpleNamespace(name='transform', rules={'transform': rule})
