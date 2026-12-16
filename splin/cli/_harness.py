import io
import os
import tempfile
from pathlib import Path
from unittest import mock

from splin.cli import main

NAMES = ("CI", "SPLIN_FORMATTER", "SPLIN_FILES", "SPLIN_TIME")


def _is_text(path):
    return path.is_file() and not {".git", "__pycache__"} & set(path.parts)


def _write(files):
    for name, text in files.items():
        Path(name).parent.mkdir(parents=True, exist_ok=True)
        Path(name).write_text(text)


def run(argv, files=None, env=None, setup=None):
    out, err = io.StringIO(), io.StringIO()
    previous = Path.cwd()
    with mock.patch.dict(os.environ, env or {}), tempfile.TemporaryDirectory() as directory:
        for name in set(NAMES) - set(env or {}):
            os.environ.pop(name, None)
        os.chdir(directory)
        _write(files or {})
        if setup:
            setup()
        try:
            code = main(argv, out=out, err=err)
            paths = [path for path in Path().rglob("*") if _is_text(path)]
            content = {path.as_posix(): path.read_text() for path in paths}
        finally:
            os.chdir(previous)
    return code, out.getvalue(), err.getvalue(), content
