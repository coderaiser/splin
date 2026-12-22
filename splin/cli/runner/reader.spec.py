from pathlib import Path

from tapify import test

from splin.cli.runner.reader import read


@test('reader: read gives the source of a file')
def _(t):
    result = read(Path(__file__))[0][:4]
    expected = 'from'
    t.equal(result, expected)
    t.end()


@test('reader: read of a missing file gives a system place')
def _(t):
    source, places = read(Path('missing-file.py'))
    expected = (None, 'system', 1)
    t.deep_equal((source, places[0].rule, places[0].position.line), expected)
    t.end()
