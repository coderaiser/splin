from splin.plugins.for_in import remove_useless_keys as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/remove-useless-keys: report: remove_useless_keys')
def _(t):
    t.report('remove_useless_keys', ["Remove useless '.keys()'", "Remove useless '.keys()'"])
    t.end()


@test('for-in/remove-useless-keys: transform: remove_useless_keys')
def _(t):
    t.transform('remove_useless_keys')
    t.end()


@test('for-in/remove-useless-keys: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/remove-useless-keys: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
