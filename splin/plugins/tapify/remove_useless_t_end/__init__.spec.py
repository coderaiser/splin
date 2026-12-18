from splin.plugins.tapify import remove_useless_t_end as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/remove-useless-t-end: report: remove_useless_t_end')
def _(t):
    t.report('remove_useless_t_end', "Avoid useless 't.end()'")
    t.end()


@test('tapify/remove-useless-t-end: transform: remove_useless_t_end')
def _(t):
    t.transform('remove_useless_t_end')
    t.end()


@test('tapify/remove-useless-t-end: no report: no_remove_useless_t_end')
def _(t):
    t.no_report('no_remove_useless_t_end')
    t.end()


@test('tapify/remove-useless-t-end: no transform: no_remove_useless_t_end')
def _(t):
    t.no_transform('no_remove_useless_t_end')
    t.end()


@test('tapify/remove-useless-t-end: report: nested_with')
def _(t):
    t.report('nested_with', "Avoid useless 't.end()'")
    t.end()


@test('tapify/remove-useless-t-end: transform: nested_with')
def _(t):
    t.transform('nested_with')
    t.end()


@test('tapify/remove-useless-t-end: no report: no_remove_nested_with')
def _(t):
    t.no_report('no_remove_nested_with')
    t.end()


@test('tapify/remove-useless-t-end: no transform: no_remove_nested_with')
def _(t):
    t.no_transform('no_remove_nested_with')
    t.end()
