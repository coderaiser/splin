from splin.plugins.splin import replace_test_message as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/replace-test-message: report: replace_test_message')
def _(t):
    t.report(
        'replace_test_message',
        "Use ': report' in test message when using 't.report()'",
    )
    t.end()


def _message(kind, name):
    return f"Use ': {kind}' in test message when using 't.{name}()'"


@test('splin/replace-test-message: report: kinds')
def _(t):
    t.report(
        'kinds',
        [
            _message('report with options', 'report_with_options'),
            _message('no report', 'no_report'),
            _message('no report with options', 'no_report_with_options'),
            _message('transform', 'transform'),
            _message('transform with options', 'transform_with_options'),
            _message('no transform', 'no_transform'),
            _message('no transform with options', 'no_transform_with_options'),
        ],
    )
    t.end()


@test('splin/replace-test-message: transform: replace_test_message')
def _(t):
    t.transform('replace_test_message')
    t.end()


@test('splin/replace-test-message: transform: kinds')
def _(t):
    t.transform('kinds')
    t.end()


@test('splin/replace-test-message: transform: nested')
def _(t):
    t.transform('nested')
    t.end()


@test('splin/replace-test-message: no report: no_replace_test_message')
def _(t):
    t.no_report('no_replace_test_message')
    t.end()


@test('splin/replace-test-message: no transform: no_replace_test_message')
def _(t):
    t.no_transform('no_replace_test_message')
    t.end()


@test('splin/replace-test-message: transform: addons')
def _(t):
    t.transform('addons')
    t.end()
