import subprocess
from unittest import mock

from tapify import test

from splin import exit_codes
from splin.cli._harness import run

SOURCE = 't.equal(expected, a)\n'


@test('cli: --ruff-format formats the fixed files')
def _(t):
    with mock.patch.object(subprocess, 'run') as ruff:
        run(['--fix', '--ruff-format', 'a.spec.py'], {'a.spec.py': SOURCE})
    result = ruff.call_args.args[0]
    expected = ['ruff', 'format', 'a.spec.py']
    t.deep_equal(result, expected)
    t.end()


@test('cli: --ruff-format with no ruff gives UNHANDLED')
def _(t):
    with mock.patch.object(subprocess, 'run', side_effect=OSError('no ruff')):
        result = run(['--fix', '--ruff-format', 'a.spec.py'], {'a.spec.py': SOURCE})[0]
    t.equal(result, exit_codes.UNHANDLED)
    t.end()
