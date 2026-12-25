import shutil
import subprocess
from unittest import mock

from tapify import test

from splin import exit_codes
from splin.cli._harness import run

SOURCE = 't.equal(expected, a)\n'


CONFIG = {'ruff.toml': '', 'a.spec.py': SOURCE}


def _fix(files, **kwargs):
    with (
        mock.patch.object(shutil, 'which', return_value='ruff'),
        mock.patch.object(subprocess, 'run', **kwargs) as ruff,
    ):
        code = run(['--fix', 'a.spec.py'], files)[0]
    return code, ruff


@test('cli: --fix runs ruff format on the fixed files')
def _(t):
    result = _fix(CONFIG)[1].call_args.args[0]
    expected = ['ruff', 'format', '--force-exclude', 'a.spec.py']
    t.deep_equal(result, expected)
    t.end()


@test('cli: --fix finds the ruff section of pyproject.toml')
def _(t):
    files = {'pyproject.toml': '[tool.ruff]\n', 'a.spec.py': SOURCE}
    result = _fix(files)[1].call_count
    t.equal(result, 1)
    t.end()


@test('cli: --fix runs no ruff with no ruff config')
def _(t):
    files = {'pyproject.toml': 'bad = [', 'a.spec.py': SOURCE}
    result = _fix(files)[1].call_count
    t.equal(result, 0)
    t.end()


@test('cli: a failed ruff format gives UNHANDLED')
def _(t):
    result = _fix(CONFIG, side_effect=OSError('no ruff'))[0]
    t.equal(result, exit_codes.UNHANDLED)
    t.end()
