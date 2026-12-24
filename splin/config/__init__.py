import copy
import fnmatch
import tomllib
from pathlib import Path
from types import SimpleNamespace
from typing import Any

__all__ = [
    'DEFAULT',
    'ConfigError',
    'find_base',
    'is_ignored',
    'load',
    'relative_to_base',
    'rules_of',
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
        'logical_expressions',
        'assignment',
        'math',
        'remove_print',
        'regexp',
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
    'rules': {
        'tapify': 'off',
        'splin': 'off',
        'type-checker': 'off',
        'imports/apply-all': 'off',
        'types/apply-isinstance': 'off',
        'remove-print': 'off',
    },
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
NAMES = ('.splin.toml', 'pyproject.toml')


class ConfigError(Exception):
    @classmethod
    def unknown(cls, path, keys):
        return cls(f'{path}: unknown key: {", ".join(keys)}')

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


def _found(directory):
    for name in NAMES:
        path = directory / name
        section = _section(path) if path.is_file() else None
        if section is not None:
            return path, section
    return None


def _chain(directory):
    start = Path(directory).resolve()
    found = [_found(parent) for parent in [*reversed(start.parents), start]]
    return [item for item in found if item]


def find_base(directory):
    chain = _chain(directory)
    return chain[0][0].parent if chain else Path(directory).resolve()


def _anchor(glob, prefix):
    if not prefix or '/' not in glob or glob.startswith('**/'):
        return glob
    return f'{prefix}/{glob}'


def _anchored(section, prefix):
    if isinstance(section.get('ignore'), list):
        ignore = [_anchor(glob, prefix) for glob in section['ignore']]
        section = {**section, 'ignore': ignore}
    if isinstance(section.get('match'), dict):
        match = {_anchor(glob, prefix): table for glob, table in section['match'].items()}
        section = {**section, 'match': match}
    return section


def _merge(config, path, section):
    unknown = sorted(set(section) - set(DEFAULT))
    if unknown:
        raise ConfigError.unknown(path, unknown)
    for key, value in section.items():
        is_table = isinstance(value, dict) and isinstance(config[key], dict)
        config[key] = {**config[key], **value} if is_table else value
    return _validate(config)


def load(directory):
    config = copy.deepcopy(DEFAULT)
    chain = _chain(directory)
    for path, section in chain:
        prefix = path.parent.relative_to(chain[0][0].parent).as_posix()
        config = _merge(config, path, _anchored(section, '' if prefix == '.' else prefix))
    return config


def relative_to_base(filename, base):
    path = Path(filename).resolve()
    if path.is_relative_to(base):
        return path.relative_to(base).as_posix()
    return path.as_posix()


def _state(value):
    state, *rest = value if isinstance(value, list) else [value]
    options = rest[0] if rest else {}
    if isinstance(state, dict):
        return 'on', state
    return state, options


def _tables(config, filename):
    path = Path(filename)
    return [
        config['rules'],
        *(
            table
            for glob, table in config['match'].items()
            if fnmatch.fnmatch(path.as_posix(), glob) or fnmatch.fnmatch(path.name, glob)
        ),
    ]


def rules_of(config, filename):
    merged = {}
    for table in _tables(config, filename):
        for key, value in table.items():
            state, options = _state(value)
            previous = merged.get(key, ['on', {}])[1]
            merged[key] = [state, {**previous, **options}]
    return merged


def _is_on(config, filename, plugin, rule):
    rules = rules_of(config, filename)
    state = True
    for key in (plugin, f'{plugin}/{rule}'):
        if key in rules:
            state = rules[key][0] not in ('off', False)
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
