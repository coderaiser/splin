import io
from pathlib import Path

from tapify import test

from splin.cli.cache import FileCache
from splin.cli.runner import Context
from splin.cli.runner.writer import write
from splin.formatters.stream import create_formatter


@test("writer: write reports a system place for a missing file")
def _(t):
    out = io.StringIO()
    context = Context(
        False, 1, [], None, create_formatter(), out, FileCache(".", "k", enabled=False, fresh=False)
    )
    write(Path("missing-file.py"), 0, 1, context)
    t.match(out.getvalue(), r"missing-file\.py:1:1: .* \(system\)")
    t.end()
