import os
import tempfile
from contextlib import contextmanager
from pathlib import Path

from tapify import test

from splin.cli.get_files import NoFilesError, get_files


def _names(arguments):
    return [path.as_posix() for path in get_files(arguments)]


@contextmanager
def _project():
    previous = Path.cwd()
    with tempfile.TemporaryDirectory() as directory:
        os.chdir(directory)
        (Path(directory) / 'pkg').mkdir()
        (Path(directory) / 'pkg' / 'a.py').write_text('')
        (Path(directory) / 'b.py').write_text('')
        (Path(directory) / 'b.txt').write_text('')
        (Path(directory) / 'pkg' / '__pycache__').mkdir()
        (Path(directory) / 'pkg' / '__pycache__' / 'c.py').write_text('')
        (Path(directory) / '.hidden').mkdir()
        (Path(directory) / '.hidden' / 'd.py').write_text('')
        try:
            yield
        finally:
            os.chdir(previous)


@test('get_files: a directory gives its python files')
def _(t):
    with _project():
        result = _names(['pkg'])
        expected = ['pkg/a.py']
        t.deep_equal(result, expected)
        t.end()


@test('get_files: a file gives itself')
def _(t):
    with _project():
        result = _names(['b.txt'])
        expected = ['b.txt']
        t.deep_equal(result, expected)
        t.end()


@test('get_files: a glob gives the matches')
def _(t):
    with _project():
        result = _names(['*.py'])
        expected = ['b.py']
        t.deep_equal(result, expected)
        t.end()


@test('get_files: a path is not repeated')
def _(t):
    with _project():
        result = _names(['b.py', '*.py'])
        expected = ['b.py']
        t.deep_equal(result, expected)
        t.end()


@test('get_files: no match raises NoFilesError')
def _(t):
    with _project():
        try:
            get_files(['nothing'])
        except NoFilesError as error:
            result = str(error)
    expected = 'nothing'
    t.equal(result, expected)
    t.end()


@test('get_files: a directory skips hidden directories and __pycache__')
def _(t):
    with _project():
        result = _names(['.'])
        expected = ['b.py', 'pkg/a.py']
        t.deep_equal(result, expected)
        t.end()
