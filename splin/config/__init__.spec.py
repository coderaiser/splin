import tempfile
from pathlib import Path
from types import SimpleNamespace

from tapify import test

from splin.config import DEFAULT, ConfigError, is_ignored, load, rules_of, select_plugins


def _load(files):
    with tempfile.TemporaryDirectory() as directory:
        for name, text in files.items():
            (Path(directory) / name).write_text(text)
        return load(directory)


def _error(files):
    try:
        _load(files)
    except ConfigError as error:
        return str(error)
    return None


def _plugin():
    rule = SimpleNamespace(report=lambda: 'm', replace=dict)
    return SimpleNamespace(name='p', rules={'a': rule, 'b': rule})


def _names(config, filename):
    return sorted(select_plugins(config, [_plugin()], filename)[0].rules)


@test('config: load gives the default with no file')
def _(t):
    result = _load({})
    t.deep_equal(result, DEFAULT)
    t.end()


@test('config: load reads .splin.toml')
def _(t):
    expected = ['x']
    result = _load({'.splin.toml': 'plugins = ["x"]'})['plugins']
    t.deep_equal(result, expected)
    t.end()


@test('config: load keeps the default rules')
def _(t):
    result = _load({'.splin.toml': 'plugins = ["x"]'})['rules']
    t.deep_equal(result, DEFAULT['rules'])
    t.end()


@test('config: load reads the tool.splin table of pyproject.toml')
def _(t):
    expected = ['y']
    result = _load({'pyproject.toml': '[tool.splin]\nplugins = ["y"]'})['plugins']
    t.deep_equal(result, expected)
    t.end()


@test('config: load skips a pyproject.toml with no tool.splin')
def _(t):
    result = _load({'pyproject.toml': "[project]\nname = 'a'"})
    t.deep_equal(result, DEFAULT)
    t.end()


@test('config: load does not change the default')
def _(t):
    _load({'.splin.toml': 'plugins = ["x"]'})
    expected = [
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
    ]
    result = DEFAULT['plugins']
    t.deep_equal(result, expected)
    t.end()


@test('config: a TOML error gives ConfigError')
def _(t):
    t.match(_error({'.splin.toml': 'plugins = ['}), r'\.splin\.toml')
    t.end()


@test('config: plugins that is not a list gives ConfigError')
def _(t):
    t.match(_error({'.splin.toml': 'plugins = 1'}), 'plugins')
    t.end()


@test('config: plugins with a number inside gives ConfigError')
def _(t):
    t.match(_error({'.splin.toml': 'plugins = [1]'}), 'plugins')
    t.end()


@test('config: rules that is not a table gives ConfigError')
def _(t):
    t.match(_error({'.splin.toml': 'rules = 1'}), 'tables')
    t.end()


@test('config: match that is not a table gives ConfigError')
def _(t):
    t.match(_error({'.splin.toml': 'match = 1'}), 'tables')
    t.end()


@test('config: a match entry that is not a table gives ConfigError')
def _(t):
    t.match(_error({'.splin.toml': "[match]\n'*.py' = 1"}), 'match')
    t.end()


@test('config: select_plugins keeps all rules with an empty config')
def _(t):
    result = _names({'rules': {}, 'match': {}}, 'x.py')
    expected = ['a', 'b']
    t.deep_equal(result, expected)
    t.end()


@test('config: select_plugins drops a rule that is off')
def _(t):
    result = _names({'rules': {'p/a': 'off'}, 'match': {}}, 'x.py')
    expected = ['b']
    t.deep_equal(result, expected)
    t.end()


@test('config: select_plugins drops a plugin that is off')
def _(t):
    result = _names({'rules': {'p': 'off'}, 'match': {}}, 'x.py')
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test('config: a rule with options is on')
def _(t):
    result = _names({'rules': {'p/a': {'x': 1}}, 'match': {}}, 'x.py')
    expected = ['a', 'b']
    t.deep_equal(result, expected)
    t.end()


@test('config: match turns a plugin on for a file')
def _(t):
    config = {'rules': {'p': 'off'}, 'match': {'*.spec.py': {'p': 'on'}}}
    result = _names(config, 'dir/x.spec.py')
    expected = ['a', 'b']
    t.deep_equal(result, expected)
    t.end()


@test('config: match does not touch another file')
def _(t):
    config = {'rules': {'p': 'off'}, 'match': {'*.spec.py': {'p': 'on'}}}
    result = _names(config, 'dir/x.py')
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test('config: match with a path glob works')
def _(t):
    config = {'rules': {'p': 'off'}, 'match': {'dir/*': {'p': 'on'}}}
    result = _names(config, 'dir/x.py')
    expected = ['a', 'b']
    t.deep_equal(result, expected)
    t.end()


@test('config: ignore that is not a list gives ConfigError')
def _(t):
    t.match(_error({'.splin.toml': 'ignore = 1'}), 'ignore')
    t.end()


@test('config: is_ignored matches a glob')
def _(t):
    t.ok(is_ignored({'ignore': ['**/fixture/**']}, 'a/fixture/b.py'))
    t.end()


@test('config: is_ignored matches a fixture directory at the root')
def _(t):
    t.ok(is_ignored({'ignore': DEFAULT['ignore']}, 'fixture/b.py'))
    t.end()


@test('config: is_ignored does not match another path')
def _(t):
    t.not_ok(is_ignored({'ignore': ['**/fixture/**']}, 'a/b.py'))
    t.end()


@test('config: the boundaries plugin is not a default plugin')
def _(t):
    t.not_ok('boundaries' in DEFAULT['plugins'])
    t.end()


def _imports(filename):
    plugin = SimpleNamespace(name='imports', rules={'remove-unused': object()})
    return list(select_plugins(DEFAULT, [plugin], filename)[0].rules)


@test('config: the default turns imports off for __init__.py')
def _(t):
    result = _imports('splin/__init__.py')
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test('config: the default keeps imports on for another file')
def _(t):
    result = _imports('splin/cli.py')
    expected = ['remove-unused']
    t.deep_equal(result, expected)
    t.end()


def _nested(files, directory):
    with tempfile.TemporaryDirectory() as root:
        for name, text in files.items():
            path = Path(root) / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        return load(Path(root) / directory)


@test('config: load reads the config of a parent directory')
def _(t):
    expected = ['x']
    result = _nested({'.splin.toml': 'plugins = ["x"]', 'a/b.py': ''}, 'a')['plugins']
    t.deep_equal(result, expected)
    t.end()


@test('config: load merges a nested config over the parent one')
def _(t):
    files = {
        '.splin.toml': '[rules]\n"a" = "off"\n"b" = "off"',
        'sub/.splin.toml': '[rules]\n"b" = "on"',
    }
    result = _nested(files, 'sub')['rules']
    expected = {**DEFAULT['rules'], 'a': 'off', 'b': 'on'}
    t.deep_equal(result, expected)
    t.end()


@test('config: a path glob of a nested config is relative to its directory')
def _(t):
    files = {'.splin.toml': '', 'sub/.splin.toml': 'ignore = ["gen/*", "*.tmp.py"]'}
    result = _nested(files, 'sub')['ignore']
    expected = ['sub/gen/*', '*.tmp.py']
    t.deep_equal(result, expected)
    t.end()


@test('config: an unknown key gives ConfigError')
def _(t):
    t.match(_error({'.splin.toml': 'plugin = ["x"]'}), 'unknown key: plugin')
    t.end()


@test('config: the default ignores venv and node_modules')
def _(t):
    names = ['venv/a.py', 'x/env/a.py', 'node_modules/a.py', 'build/a.py', 'dist/a.py']
    result = [is_ignored(DEFAULT, name) for name in [*names, 'lib/site-packages/a.py', 'src/a.py']]
    expected = [True] * 6 + [False]
    t.deep_equal(result, expected)
    t.end()


@test('config: rules_of keeps the options when a later table turns a rule on')
def _(t):
    config = {'rules': {'p/a': ['on', {'x': 1}]}, 'match': {'*.py': {'p/a': 'on'}}}
    result = rules_of(config, 'a.py')
    expected = {'p/a': ['on', {'x': 1}]}
    t.deep_equal(result, expected)
    t.end()


@test('config: a rule that is off in a list is dropped')
def _(t):
    result = _names({'rules': {'p/a': ['off', {}]}, 'match': {}}, 'x.py')
    expected = ['b']
    t.deep_equal(result, expected)
    t.end()
