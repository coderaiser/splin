import copy
import fnmatch
import tomllib
from pathlib import Path
from types import SimpleNamespace
from typing import Any

__all__ = [
    'DEFAULT',
    'ConfigError',
    'is_ignored',
    'load',
    'select_plugins',
]

DEFAULT: dict[str, Any] = {
    'plugins': [
        'tapify',
        'splin',
        'remove_useless_comments',
        'remove_breakpoint',
        'remove_useless_continue',
        'imports',
        'arguments',
        'variables',
        'for_in',
        'declare_before_reference',
        'asyncio',
        'conditions',
        'returns',
        'remove_unreachable_code',
        'merge_duplicate_functions',
        'types',
        'classes',
        'errors',
        'dicts',
        'strings',
        'functions',
        'files',
        'literals',
        'transformers',
        'huggingface_hub',
        'fastapi',
        'django',
        'unittest',
        'datetime',
        'subprocess',
        'numpy',
        'torch',
        'pandas',
        'type_checker',
    ],
    'ignore': [
        '**/fixture/**',
        '**/venv/**',
        '**/env/**',
        '**/node_modules/**',
        '**/build/**',
        '**/dist/**',
        '**/site-packages/**',
    ],
    'rules': {'tapify': 'off', 'splin': 'off', 'type-checker': 'off', 'imports/apply-all': 'off'},
    'match': {
        '*.spec.py': {'tapify': 'on'},
        '__init__.py': {
            'imports/apply-all': 'on',
            'imports/remove-unused': 'off',
            'imports/remove-useless-alias': 'off',
        },
    },
}


BAD_PLUGINS = 'plugins and ignore must be lists of strings'
BAD_TABLES = 'rules and match must be tables'
BAD_MATCH = 'each entry of match must be a table'


class ConfigError(Exception):
    @classmethod
    def syntax(cls, path, error):
        return cls(f'{path}: {error}')


def _section(path):
    try:
        data = tomllib.loads(path.read_text())
    except tomllib.TOMLDecodeError as error:
        raise ConfigError.syntax(path, error) from error
    if path.name == 'pyproject.toml':
        return data.get('tool', {}).get('splin')
    return data


def _validate(config):
    plugins, rules, match = config['plugins'], config['rules'], config['match']
    for lists in (plugins, config['ignore']):
        if not isinstance(lists, list) or not all(isinstance(name, str) for name in lists):
            raise ConfigError(BAD_PLUGINS)
    if not isinstance(rules, dict) or not isinstance(match, dict):
        raise ConfigError(BAD_TABLES)
    if not all(isinstance(value, dict) for value in match.values()):
        raise ConfigError(BAD_MATCH)
    return config


def _matches(path, glob):
    if fnmatch.fnmatch(path, glob):
        return True
    return glob.startswith('**/') and fnmatch.fnmatch(path, glob.removeprefix('**/'))


def is_ignored(config, filename):
    return any(_matches(Path(filename).as_posix(), glob) for glob in config['ignore'])


def load(directory):
    for name in ('.splin.toml', 'pyproject.toml'):
        path = Path(directory) / name
        section = _section(path) if path.is_file() else None
        if section is not None:
            config = copy.deepcopy(DEFAULT)
            for key, value in section.items():
                config[key] = {**config[key], **value} if isinstance(value, dict) else value
            return _validate(config)
    return copy.deepcopy(DEFAULT)


def _is_on(config, filename, plugin, rule):
    tables = [config['rules']]
    tables += [
        table
        for glob, table in config['match'].items()
        if fnmatch.fnmatch(Path(filename).as_posix(), glob)
        or fnmatch.fnmatch(Path(filename).name, glob)
    ]
    state = True
    for key in (plugin, f'{plugin}/{rule}'):
        for table in tables:
            if key in table:
                state = table[key] != 'off'
    return state


def select_plugins(config, plugins, filename):
    return [
        SimpleNamespace(
            name=plugin.name,
            rules={
                rule: module
                for rule, module in plugin.rules.items()
                if _is_on(config, filename, plugin.name, rule)
            },
        )
        for plugin in plugins
    ]
