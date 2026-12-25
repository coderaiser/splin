import io
import tempfile
from pathlib import Path

from tapify import test

from splin.cli.cache import FileCache
from splin.cli.runner import Context
from splin.cli.runner.writer import write
from splin.formatters.stream import create_formatter
from splin.runner import Place, Position


@test('writer: write reports a system place for a missing file')
def _(t):
    out = io.StringIO()
    context = Context(
        False, 1, [], None, create_formatter(), out, FileCache('.', 'k', enabled=False, fresh=False)
    )
    write(Path('missing-file.py'), 0, 1, context)
    t.match(out.getvalue(), r'missing-file\.py\n 1:1  error   .*  system ')
    t.end()


def _cached(fix):
    directory = Path(tempfile.mkdtemp())
    path = directory / 'a.py'
    path.write_text('x = 1\n')
    cache = FileCache(directory, 'k', enabled=True, fresh=False)
    cache.set(path, [Place('p/r', 'bad', Position(1, 0))])
    out = io.StringIO()
    context = Context(fix, 1, [], None, create_formatter(), out, cache)
    write(path, 0, 1, context)
    return out.getvalue()


@test('writer: write in check mode reports the places from the cache')
def _(t):
    t.match(_cached(False), r'a\.py\n 1:0  error   bad')
    t.end()


@test('writer: write in fix mode lints a file again when the cache has places')
def _(t):
    t.not_ok(_cached(True))
    t.end()
