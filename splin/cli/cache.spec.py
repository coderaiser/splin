import tempfile
from pathlib import Path

from tapify import test

from splin.cli.cache import FileCache, options_key
from splin.runner import Place, Position

PLACE = Place('p/r', 'bad', Position(1, 2))


def _setup(**options):
    directory = Path(tempfile.mkdtemp())
    path = directory / 'a.py'
    path.write_text('x = 1\n')
    return directory, path, FileCache(directory, 'k', enabled=True, fresh=False, **options)


@test('cache: get gives nothing for an unknown file')
def _(t):
    _, path, cache = _setup()
    cache.get(path)
    t.not_ok(cache.get(path))
    t.end()


@test('cache: get gives the places that set stored')
def _(t):
    _, path, cache = _setup()
    cache.set(path, [PLACE])
    result = cache.get(path)
    expected = [PLACE]
    t.deep_equal(result, expected)
    t.end()


@test('cache: get gives nothing after the file changes')
def _(t):
    _, path, cache = _setup()
    cache.set(path, [PLACE])
    path.write_text('x = 22\n')
    cache.get(path)
    t.not_ok(cache.get(path))
    t.end()


@test('cache: get gives nothing for another key')
def _(t):
    directory, path, cache = _setup()
    cache.set(path, [PLACE])
    cache.save()
    other = FileCache(directory, 'other', enabled=True, fresh=False)
    other.get(path)
    t.not_ok(other.get(path))
    t.end()


@test('cache: save and a new cache keep the entries')
def _(t):
    directory, path, cache = _setup()
    cache.set(path, [PLACE])
    cache.save()
    result = FileCache(directory, 'k', enabled=True, fresh=False).get(path)
    expected = [PLACE]
    t.deep_equal(result, expected)
    t.end()


@test('cache: fresh ignores the saved entries')
def _(t):
    directory, path, cache = _setup()
    cache.set(path, [PLACE])
    cache.save()
    FileCache(directory, 'k', enabled=True, fresh=True).get(path)
    t.not_ok(FileCache(directory, 'k', enabled=True, fresh=True).get(path))
    t.end()


@test('cache: a disabled cache stores nothing')
def _(t):
    directory, path, _ = _setup()
    cache = FileCache(directory, 'k', enabled=False, fresh=False)
    cache.set(path, [PLACE])
    cache.save()
    expected = (None, False)
    t.deep_equal((cache.get(path), (directory / '.splin_cache').exists()), expected)
    t.end()


@test('cache: set skips a file that does not exist')
def _(t):
    directory, _, cache = _setup()
    cache.set(directory / 'missing.py', [PLACE])
    expected = {}
    result = cache.entries
    t.deep_equal(result, expected)
    t.end()


@test('cache: options_key changes with the options')
def _(t):
    t.not_equal(options_key(1), options_key(2))
    t.end()


@test('cache: save writes the entries into the cache directory')
def _(t):
    directory, path, cache = _setup()
    cache.set(path, [PLACE])
    cache.save()
    t.ok((directory / '.splin_cache' / 'cache.json').is_file())
    t.end()


@test('cache: save ignores the cache directory for git')
def _(t):
    directory, _, cache = _setup()
    cache.save()
    result = (directory / '.splin_cache' / '.gitignore').read_text()
    expected = '*\n'
    t.equal(result, expected)
    t.end()


@test('cache: save tags the directory as a cache')
def _(t):
    directory, _, cache = _setup()
    cache.save()
    result = (directory / '.splin_cache' / 'CACHEDIR.TAG').read_text()
    t.ok(result.startswith('Signature: 8a477f597d28d172789f06886806bc55'))
    t.end()


@test('cache: save works when the cache directory exists')
def _(t):
    _, _, cache = _setup()
    cache.save()
    cache.save()
    t.ok(cache.path.is_file())
    t.end()


@test('cache: get with clean_only gives nothing for places')
def _(t):
    _, path, cache = _setup()
    cache.set(path, [PLACE])
    t.not_ok(cache.get(path, clean_only=True))
    t.end()


@test('cache: get with clean_only gives an empty list for a clean file')
def _(t):
    _, path, cache = _setup()
    cache.set(path, [])
    result = cache.get(path, clean_only=True)
    expected = []
    t.deep_equal(result, expected)
    t.end()
