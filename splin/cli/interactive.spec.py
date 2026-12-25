import io
import sys
from unittest import mock

from tapify import test

from splin import exit_codes
from splin.cli._harness import run

SOURCE = 't.equal(expected, a)\n'


def _answer(text):
    with mock.patch.object(sys, 'stdin', io.StringIO(text)):
        return run(['-i', 'a.spec.py'], {'a.spec.py': SOURCE})


@test('cli: --interactive takes the number of a formatter')
def _(t):
    t.match(_answer('2\n')[1], r'a\.spec\.py\n 1:0 ')
    t.end()


@test('cli: --interactive with no answer gives INTERACTIVE_CANCELED')
def _(t):
    result = _answer('\n')[0]
    t.equal(result, exit_codes.INTERACTIVE_CANCELED)
    t.end()
