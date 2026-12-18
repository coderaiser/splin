from splin.plugins.tapify import remove_default_messages as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/remove-default-messages: report: remove_default_messages')
def _(t):
    t.report('remove_default_messages', 'Avoid passing default messages to operators')
    t.end()


@test('tapify/remove-default-messages: transform: remove_default_messages')
def _(t):
    t.transform('remove_default_messages')
    t.end()


@test('tapify/remove-default-messages: no report: no_remove_default_messages')
def _(t):
    t.no_report('no_remove_default_messages')
    t.end()


@test('tapify/remove-default-messages: no transform: no_remove_default_messages')
def _(t):
    t.no_transform('no_remove_default_messages')
    t.end()
