from splin.plugins import tapify as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


@test('tapify: transform: add_t_end')
def _(t):
    t.transform('add_t_end')
    t.end()


@test('tapify: transform: apply_assertions_order')
def _(t):
    t.transform('apply_assertions_order')
    t.end()


@test('tapify: transform: convert_deep_equal_to_equal')
def _(t):
    t.transform('convert_deep_equal_to_equal')
    t.end()


@test('tapify: transform: convert_equal_to_deep_equal')
def _(t):
    t.transform('convert_equal_to_deep_equal')
    t.end()


@test('tapify: transform: convert_equal_to_not_ok')
def _(t):
    t.transform('convert_equal_to_not_ok')
    t.end()


@test('tapify: transform: convert_equal_to_ok')
def _(t):
    t.transform('convert_equal_to_ok')
    t.end()


@test('tapify: transform: convert_ok_to_not_ok')
def _(t):
    t.transform('convert_ok_to_not_ok')
    t.end()


@test('tapify: transform: extract_result_from_assertion')
def _(t):
    t.transform('extract_result_from_assertion')
    t.end()


@test('tapify: transform: remove_default_messages')
def _(t):
    t.transform('remove_default_messages')
    t.end()


@test('tapify: transform: remove_only')
def _(t):
    t.transform('remove_only')
    t.end()


@test('tapify: transform: remove_skip')
def _(t):
    t.transform('remove_skip')
    t.end()


@test('tapify: transform: remove_useless_condition')
def _(t):
    t.transform('remove_useless_condition')
    t.end()


@test('tapify: transform: remove_useless_prefix')
def _(t):
    t.transform('remove_useless_prefix')
    t.end()


@test('tapify: transform: remove_useless_t_end')
def _(t):
    t.transform('remove_useless_t_end')
    t.end()


@test('tapify: transform: switch_expected_with_result')
def _(t):
    t.transform('switch_expected_with_result')
    t.end()


@test('tapify: transform: convert_ok_to_pass')
def _(t):
    t.transform('convert_ok_to_pass')
    t.end()


@test('tapify: transform: convert_ok_to_match')
def _(t):
    t.transform('convert_ok_to_match')
    t.end()


@test('tapify: transform: convert_match_regexp_to_string')
def _(t):
    t.transform('convert_match_regexp_to_string')
    t.end()


@test('tapify: transform: add_args')
def _(t):
    t.transform('add_args')
    t.end()


@test('tapify: transform: move_t_end_inside_with')
def _(t):
    t.transform('move_t_end_inside_with')
    t.end()
