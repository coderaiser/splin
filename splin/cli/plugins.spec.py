import os
import sys
import tempfile
from pathlib import Path
from unittest import mock

from tapify import test

from splin.cli.plugins import load_plugin

PLUGIN = (
    "def report():\n    return 'no foo'\n\n\ndef replace():\n    return {'foo(__a)': 'bar(__a)'}\n"
)


def _installed(files, name):
    with tempfile.TemporaryDirectory() as directory:
        for path, text in files.items():
            found = Path(directory) / path
            found.parent.mkdir(parents=True, exist_ok=True)
            found.write_text(text)
        with (
            mock.patch.object(sys, 'path', [directory, *sys.path]),
            mock.patch.dict(os.environ, {'HOME': directory, 'USERPROFILE': directory}),
        ):
            try:
                return sorted(load_plugin(name).rules)
            except ImportError as error:
                return str(error)


@test('plugins: a package splin_plugin_<name> is a plugin')
def _(t):
    files = {'splin_plugin_demo_a.py': "name = 'demo-a'\nrules = {'x': None}\n"}
    result = _installed(files, 'demo-a')
    expected = ['x']
    t.deep_equal(result, expected)
    t.end()


@test('plugins: an entry point is a plugin')
def _(t):
    files = {
        'demo_module.py': "name = 'demo-b'\nrules = {'y': None}\n",
        'demo-1.0.dist-info/METADATA': 'Name: demo\nVersion: 1.0\n',
        'demo-1.0.dist-info/entry_points.txt': '[splin.plugins]\ndemo_b = demo_module\n',
    }
    result = _installed(files, 'demo_b')
    expected = ['y']
    t.deep_equal(result, expected)
    t.end()


@test('plugins: a codemod of the home directory is a plugin')
def _(t):
    result = _installed({'.splin/no_foo.py': PLUGIN}, 'no-foo')
    expected = ['no-foo']
    t.deep_equal(result, expected)
    t.end()


@test('plugins: a directory of the home directory can hold a plugin')
def _(t):
    files = {'.splin/many/__init__.py': "name = 'many'\nrules = {'z': None}\n"}
    result = _installed(files, 'many')
    expected = ['z']
    t.deep_equal(result, expected)
    t.end()


@test('plugins: a missing import inside a plugin is not hidden')
def _(t):
    files = {'splin_plugin_broken.py': 'import nothing_here\n'}
    result = _installed(files, 'broken')
    t.match(result, 'nothing_here')
    t.end()


@test('plugins: an unknown name gives ImportError')
def _(t):
    result = _installed({}, 'nope')
    expected = "Cannot find plugin 'nope'"
    t.equal(result, expected)
    t.end()
