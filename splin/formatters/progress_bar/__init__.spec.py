import io
import os

from tapify import test

from splin.formatter import FileEvent
from splin.formatters.progress_bar import ProgressBarFormatter, create_formatter
from splin.runner import Place, Position

PLACE = Place("p/r", "bad", Position(2, 3))


def _events():
    return [
        FileEvent("a.py", "", [PLACE], 0, 2, 1, 1),
        FileEvent("b.py", "", [], 1, 2, 1, 1),
    ]


def _run(formatter):
    return [formatter.report(event) for event in _events()]


@test("progress_bar: report returns nothing before the last file")
def _(t):
    t.equal(_run(ProgressBarFormatter(io.StringIO()))[0], None)
    t.end()


@test("progress_bar: report returns the dump on the last file")
def _(t):
    last = _run(ProgressBarFormatter(io.StringIO()))[1]
    t.equal(last, "\ra.py\n  2:3  bad  p/r\n\n✖ 1 errors in 1 files\n")
    t.end()


@test("progress_bar: report draws a tick for each file")
def _(t):
    stream = io.StringIO()
    _run(ProgressBarFormatter(stream))
    t.equal(stream.getvalue().count("\r["), 2)
    t.end()


@test("progress_bar: the bar shows the count of errors")
def _(t):
    stream = io.StringIO()
    _run(ProgressBarFormatter(stream))
    t.match(stream.getvalue(), r"1/2 a\.py 1")
    t.end()


@test("progress_bar: the bar shows a mark for no errors")
def _(t):
    stream = io.StringIO()
    ProgressBarFormatter(stream).report(FileEvent("a.py", "", [], 0, 1, 0, 0))
    t.match(stream.getvalue(), "👌")
    t.end()


@test("progress_bar: a clean run returns nothing")
def _(t):
    t.equal(ProgressBarFormatter(io.StringIO()).report(FileEvent("a.py", "", [], 0, 1, 0, 0)), None)
    t.end()


@test("progress_bar: report skips the bar when the count is not more than min_count")
def _(t):
    stream = io.StringIO()
    formatter = ProgressBarFormatter(stream, min_count=5)
    formatter.report(FileEvent("a.py", "", [PLACE], 0, 1, 1, 1))
    t.equal(stream.getvalue(), "")
    t.end()


@test("progress_bar: report returns the dump when the bar is skipped")
def _(t):
    formatter = ProgressBarFormatter(io.StringIO(), min_count=5)
    t.match(formatter.report(FileEvent("a.py", "", [PLACE], 0, 1, 1, 1)), "a.py")
    t.end()


@test("progress_bar: SPLIN_PROGRESS_BAR=0 turns the bar off")
def _(t):
    stream = io.StringIO()
    os.environ["SPLIN_PROGRESS_BAR"] = "0"
    try:
        _run(create_formatter(stream=stream))
    finally:
        os.environ.pop("SPLIN_PROGRESS_BAR")
    t.equal(stream.getvalue(), "")
    t.end()


@test("progress_bar: create_formatter draws on the stream")
def _(t):
    stream = io.StringIO()
    os.environ.pop("SPLIN_PROGRESS_BAR", None)
    _run(create_formatter(stream=stream))
    t.match(stream.getvalue(), r"\[")
    t.end()
