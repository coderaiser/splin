import importlib
import importlib.metadata
import runpy
from pathlib import Path
from types import SimpleNamespace

GROUP = 'splin.plugins'
PREFIX = 'splin_plugin_'
HOME = '.splin'


def _import(name):
    try:
        return importlib.import_module(name)
    except ModuleNotFoundError as error:
        if error.name != name:
            raise
    return None


def _builtin(name):
    return _import(f'{GROUP}.{name}')


def _entry_point(name):
    found = importlib.metadata.entry_points(group=GROUP, name=name)
    return next((entry.load() for entry in found), None)


def _package(name):
    return _import(f'{PREFIX}{name}')


def _codemod(name):
    directory = Path.home() / HOME
    for path in (directory / name / '__init__.py', directory / f'{name}.py'):
        if not path.is_file():
            continue
        found = SimpleNamespace(**runpy.run_path(str(path)))
        if hasattr(found, 'rules'):
            return found
        return SimpleNamespace(name=name, rules={name.replace('_', '-'): found})
    return None


def load_plugin(name):
    module_name = name.replace('-', '_')
    for find in (_builtin, _entry_point, _package, _codemod):
        found = find(module_name)
        if found is not None:
            return found
    message = f"Cannot find plugin '{name}'"
    raise ImportError(message)
