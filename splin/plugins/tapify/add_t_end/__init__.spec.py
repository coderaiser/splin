from splin.plugins.tapify import add_t_end as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/add-t-end: report: add_t_end')
def _(t):
    t.report('add_t_end', "Add missing 't.end()' at the end of the test")
    t.end()


@test('tapify/add-t-end: transform: add_t_end')
def _(t):
    t.transform('add_t_end')
    t.end()


@test('tapify/add-t-end: no report: no_add_t_end')
def _(t):
    t.no_report('no_add_t_end')
    t.end()


@test('tapify/add-t-end: no transform: no_add_t_end')
def _(t):
    t.no_transform('no_add_t_end')
    t.end()


@test('tapify/add-t-end: transform: async_test')
def _(t):
    t.transform('async_test')
    t.end()


@test('tapify/add-t-end: report: async_test')
def _(t):
    t.report('async_test', "Add missing 't.end()' at the end of the test")
    t.end()


@test('tapify/add-t-end: transform: comments')
def _(t):
    t.transform('comments')
    t.end()


@test('tapify/add-t-end: no report: async_operator')
def _(t):
    t.no_report('async_operator')
    t.end()


@test('tapify/add-t-end: no transform: async_operator')
def _(t):
    t.no_transform('async_operator')
    t.end()


@test('tapify/add-t-end: no report: callback')
def _(t):
    t.no_report('callback')
    t.end()


@test('tapify/add-t-end: no report: assign')
def _(t):
    t.no_report('assign')
    t.end()


@test('tapify/add-t-end: no report: contains')
def _(t):
    t.no_report('contains')
    t.end()


@test('tapify/add-t-end: no report: exists')
def _(t):
    t.no_report('exists')
    t.end()


@test('tapify/add-t-end: no report: inside_with')
def _(t):
    t.no_report('inside_with')
    t.end()


@test('tapify/add-t-end: no transform: inside_with')
def _(t):
    t.no_transform('inside_with')
    t.end()


@test('tapify/add-t-end: no report: inside_nested_with')
def _(t):
    t.no_report('inside_nested_with')
    t.end()


@test('tapify/add-t-end: no transform: inside_nested_with')
def _(t):
    t.no_transform('inside_nested_with')
    t.end()
