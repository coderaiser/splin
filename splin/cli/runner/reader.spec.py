from pathlib import Path
from tempfile import mkdtemp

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


@test('reader: read of a file with bad encoding gives a system place')
def _(t):
    path = Path(mkdtemp()) / 'a.py'
    path.write_bytes(b'\xff\xfe\x00')
    result = read(path)[1][0].rule
    expected = 'system'
    t.equal(result, expected)
    t.end()
