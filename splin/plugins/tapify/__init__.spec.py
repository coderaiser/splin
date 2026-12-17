from splin.plugins import tapify as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


@test('tapify: transform: add-t-end')
def _(t):
    t.transform('add_t_end')
    t.end()


@test('tapify: transform: apply-assertions-order')
def _(t):
    t.transform('apply_assertions_order')
    t.end()


@test('tapify: transform: convert-deep-equal-to-equal')
def _(t):
    t.transform('convert_deep_equal_to_equal')
    t.end()


@test('tapify: transform: convert-equal-to-deep-equal')
def _(t):
    t.transform('convert_equal_to_deep_equal')
    t.end()


@test('tapify: transform: convert-equal-to-not-ok')
def _(t):
    t.transform('convert_equal_to_not_ok')
    t.end()


@test('tapify: transform: convert-equal-to-ok')
def _(t):
    t.transform('convert_equal_to_ok')
    t.end()


@test('tapify: transform: convert-ok-to-not-ok')
def _(t):
    t.transform('convert_ok_to_not_ok')
    t.end()


@test('tapify: transform: extract-result-from-assertion')
def _(t):
    t.transform('extract_result_from_assertion')
    t.end()


@test('tapify: transform: remove-default-messages')
def _(t):
    t.transform('remove_default_messages')
    t.end()


@test('tapify: transform: remove-only')
def _(t):
    t.transform('remove_only')
    t.end()


@test('tapify: transform: remove-skip')
def _(t):
    t.transform('remove_skip')
    t.end()


@test('tapify: transform: remove-useless-condition')
def _(t):
    t.transform('remove_useless_condition')
    t.end()


@test('tapify: transform: remove-useless-prefix')
def _(t):
    t.transform('remove_useless_prefix')
    t.end()


@test('tapify: transform: remove-useless-t-end')
def _(t):
    t.transform('remove_useless_t_end')
    t.end()


@test('tapify: transform: switch-expected-with-result')
def _(t):
    t.transform('switch_expected_with_result')
    t.end()


@test('tapify: transform: convert-ok-to-pass')
def _(t):
    t.transform('convert_ok_to_pass')
    t.end()


@test('tapify: transform: convert-ok-to-match')
def _(t):
    t.transform('convert_ok_to_match')
    t.end()


@test('tapify: transform: convert-match-regexp-to-string')
def _(t):
    t.transform('convert_match_regexp_to_string')
    t.end()


@test('tapify: transform: add-args')
def _(t):
    t.transform('add_args')
    t.end()
