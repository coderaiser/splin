from splin.plugins.splin import check_declare as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/check-declare: report: check_declare')
def _(t):
    t.report(
        'check_declare',
        [
            "The declaration of 'is_world' does not bind 'is_world'",
        ],
    )
    t.end()


@test('splin/check-declare: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('splin/check-declare: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('splin/check-declare: report: repeated')
def _(t):
    t.report(
        'repeated',
        [
            "Identifier 'is_number' has already been declared",
        ],
    )
    t.end()


@test('splin/check-declare: no report: expressions')
def _(t):
    t.no_report('expressions')
    t.end()
