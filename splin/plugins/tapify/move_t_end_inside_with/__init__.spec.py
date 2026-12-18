from splin.plugins.tapify import move_t_end_inside_with as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/move-t-end-inside-with: report: move_t_end_inside_with')
def _(t):
    t.report('move_t_end_inside_with', "Move 't.end()' inside the 'with' block")
    t.end()


@test('tapify/move-t-end-inside-with: transform: move_t_end_inside_with')
def _(t):
    t.transform('move_t_end_inside_with')
    t.end()


@test('tapify/move-t-end-inside-with: transform: nested')
def _(t):
    t.transform('nested')
    t.end()


@test('tapify/move-t-end-inside-with: no report: no_move_t_end_inside_with')
def _(t):
    t.no_report('no_move_t_end_inside_with')
    t.end()


@test('tapify/move-t-end-inside-with: no transform: no_move_t_end_inside_with')
def _(t):
    t.no_transform('no_move_t_end_inside_with')
    t.end()
