from tapify import test

from splin.formatter import FileEvent
from splin.formatters.frame import create_formatter
from splin.runner import Place, Position

PLACE = Place("p/r", "bad", Position(2, 3))
CLEAN = FileEvent("a.py", "x = 1\n", [], 0, 1, 0, 0)
FIRST = FileEvent("a.py", "x = 1\ny = (\n", [PLACE], 0, 2, 1, 1)
LAST = FileEvent("b.py", "", [], 1, 2, 1, 1)


@test("frame: report shows the frame and the summary on the last file")
def _(t):
    event = FileEvent("a.py", "x\n", [PLACE], 0, 1, 1, 1)
    t.match(
        create_formatter().report(event),
        r"\^\n\n✖ 1 error in 1 file\n  fixable with the `--fix` option\n$",
    )
    t.end()


@test("frame: report returns nothing for a clean file")
def _(t):
    result = create_formatter().report(CLEAN)
    t.not_ok(create_formatter().report(CLEAN))
    t.end()
