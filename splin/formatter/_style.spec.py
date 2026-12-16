from tapify import test

from splin.formatter import paint, style


@test("style: style gives plain text when it is disabled")
def _(t):
    t.equal(style("a", "red", enabled=False), "a")
    t.end()


@test("style: style adds the codes when it is enabled")
def _(t):
    t.equal(style("a", "bold", "red", enabled=True), "\x1b[1;31ma\x1b[0m")
    t.end()


@test("style: style checks the terminal by default")
def _(t):
    t.not_match(style("a", "red"), "\x1b")
    t.end()


@test("style: paint adds raw codes")
def _(t):
    t.equal(paint("a", "38", "5", enabled=True), "\x1b[38;5ma\x1b[0m")
    t.end()
