from tapify import test

from splin.formatter import FileEvent
from splin.formatters.progress import create_formatter
from splin.runner import Place, Position

PLACE = Place("p/r", "bad", Position(2, 3))
CLEAN = FileEvent("a.py", "x = 1\n", [], 0, 1, 0, 0)
FIRST = FileEvent("a.py", "x = 1\ny = (\n", [PLACE], 0, 2, 1, 1)
LAST = FileEvent("b.py", "", [], 1, 2, 1, 1)


@test("progress: report marks a file with places")
def _(t):
    t.equal(create_formatter().report(FIRST), "x")
    t.end()


@test("progress: report marks a clean last file and prints the dump")
def _(t):
    formatter = create_formatter()
    formatter.report(FIRST)
    t.equal(formatter.report(LAST), ".\na.py\n  2:3  bad  p/r\n\n✖ 1 errors in 1 files\n")
    t.end()


@test("progress: report prints no dump for a clean run")
def _(t):
    t.equal(create_formatter().report(CLEAN), ".\n")
    t.end()
