from splin.plugins import declare_before_reference as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Declare '{}' before referencing it"


@test('declare-before-reference: report: declare')
def _(t):
    t.report(
        'declare',
        [
            "Declare 'sys' before referencing it",
            "Declare 'LIMIT' before referencing it",
            "Declare 'run' before referencing it",
        ],
    )
    t.end()


@test('declare-before-reference: transform: declare')
def _(t):
    t.transform('declare')
    t.end()


@test('declare-before-reference: report: unsafe')
def _(t):
    t.report(
        'unsafe',
        [
            "Declare 'a' before referencing it",
            "Declare 'B' before referencing it",
            "Declare 'c' before referencing it",
        ],
    )
    t.end()


@test('declare-before-reference: no transform: unsafe')
def _(t):
    t.no_transform('unsafe')
    t.end()


@test('declare-before-reference: no report: ordered')
def _(t):
    t.no_report('ordered')
    t.end()


@test('declare-before-reference: no transform: ordered')
def _(t):
    t.no_transform('ordered')
    t.end()


@test('declare-before-reference: report: mixed')
def _(t):
    t.report('mixed', [MESSAGE.format('d'), MESSAGE.format('e')])
    t.end()


@test('declare-before-reference: transform: mixed')
def _(t):
    t.transform('mixed')
    t.end()


@test('declare-before-reference: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()


@test('declare-before-reference: report: nineteen_routes')
def _(t):
    t.report('nineteen_routes', ["Declare 'b' before referencing it"])
    t.end()


@test('declare-before-reference: transform: nineteen_routes')
def _(t):
    t.transform('nineteen_routes')
    t.end()
