import os
import subprocess
import tempfile
from pathlib import Path

from tapify import test

from splin.cli.git import stage, staged_files


def _repo():
    directory = tempfile.mkdtemp()
    os.chdir(directory)
    subprocess.run(['git', 'init', '-q'], check=True)
    Path('a.py').write_text('x = 1\n')
    Path('b.txt').write_text('')


@test('git: staged_files gives the staged python files')
def _(t):
    previous = Path.cwd()
    _repo()
    subprocess.run(['git', 'add', 'a.py', 'b.txt'], check=True)
    result = [str(path) for path in staged_files()]
    os.chdir(previous)
    expected = ['a.py']
    t.deep_equal(result, expected)
    t.end()


@test('git: stage adds files')
def _(t):
    previous = Path.cwd()
    _repo()
    stage([Path('a.py')])
    result = [str(path) for path in staged_files()]
    os.chdir(previous)
    expected = ['a.py']
    t.deep_equal(result, expected)
    t.end()
