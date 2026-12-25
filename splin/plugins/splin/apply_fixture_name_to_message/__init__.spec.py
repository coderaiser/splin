from splin.plugins.splin import apply_fixture_name_to_message as rule
from splin.test import create_test

test = create_test(__file__, rule)

MESSAGE = "Apply 'fixture' name to 'message'"


@test('splin/apply-fixture-name-to-message: report: apply_fixture_name_to_message')
def _(t):
    t.report(
        'apply_fixture_name_to_message',
        [MESSAGE] * 4,
    )
    t.end()


@test('splin/apply-fixture-name-to-message: transform: apply_fixture_name_to_message')
def _(t):
    t.transform('apply_fixture_name_to_message')
    t.end()


@test('splin/apply-fixture-name-to-message: report: kind')
def _(t):
    t.report(
        'kind',
        [MESSAGE] * 6,
    )
    t.end()


@test('splin/apply-fixture-name-to-message: transform: kind')
def _(t):
    t.transform('kind')
    t.end()


@test('splin/apply-fixture-name-to-message: report: modifiers')
def _(t):
    t.report(
        'modifiers',
        [MESSAGE] * 4,
    )
    t.end()


@test('splin/apply-fixture-name-to-message: transform: modifiers')
def _(t):
    t.transform('modifiers')
    t.end()


@test('splin/apply-fixture-name-to-message: no report: no_apply_fixture_name_to_message')
def _(t):
    t.no_report('no_apply_fixture_name_to_message')
    t.end()


@test('splin/apply-fixture-name-to-message: no transform: no_apply_fixture_name_to_message')
def _(t):
    t.no_transform('no_apply_fixture_name_to_message')
    t.end()


@test('splin/apply-fixture-name-to-message: transform: an operator with options')
def _(t):
    t.transform_code(
        "@test('a: transform')\ndef _(t):\n    t.transform_with_options('x', {})\n    t.end()\n",
        "@test('a: transform: x')\ndef _(t):\n    t.transform_with_options('x', {})\n    t.end()\n",
    )
    t.end()
