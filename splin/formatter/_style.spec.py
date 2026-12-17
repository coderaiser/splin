from tapify import test

from splin.formatter import paint, style


@test("style: style gives plain text when it is disabled")
def _(t):
    result = style("a", "red", enabled=False)
    t.equal(result, "a")
    t.end()


@test("style: style adds the codes when it is enabled")
def _(t):
    result = style("a", "bold", "red", enabled=True)
    t.equal(result, "\x1b[1;31ma\x1b[0m")
    t.end()


@test("style: paint adds raw codes")
def _(t):
    result = paint("a", "38", "5", enabled=True)
    t.equal(result, "\x1b[38;5ma\x1b[0m")
    t.end()
