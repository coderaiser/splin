from tapify import test

from splin.formatter import FileEvent
from splin.formatters.dump import create_formatter, summary
from splin.runner import Place, Position

PLACE = Place("p/r", "bad", Position(2, 3))


@test("dump: report prints the places of a file")
def _(t):
    event = FileEvent("a.py", "", [PLACE], 0, 2, 1, 1)
    t.equal(create_formatter().report(event), "a.py\n  2:3  bad  p/r\n\n")
    t.end()


@test("dump: report prints the summary on the last file")
def _(t):
    event = FileEvent("a.py", "", [], 1, 2, 1, 1)
    t.equal(create_formatter().report(event), "✖ 1 errors in 1 files\n")
    t.end()


@test("dump: report prints nothing when all is clean")
def _(t):
    t.equal(create_formatter().report(FileEvent("a.py", "", [], 0, 1, 0, 0)), None)
    t.end()


@test("dump: summary is empty before the last file")
def _(t):
    t.equal(summary(FileEvent("a.py", "", [], 0, 2, 1, 1)), "")
    t.end()
