from splin.plugins.tapify import (
    apply_assertions_order,
    apply_dedent,
    convert_deep_equal_to_equal,
    convert_equal_to_deep_equal,
    convert_equal_to_not_ok,
    convert_equal_to_ok,
    convert_no_error_to_not_ok,
    convert_ok_to_not_ok,
    remove_default_messages,
    remove_only,
    remove_skip,
    remove_useless_condition,
    remove_useless_prefix,
    remove_useless_t_end,
    switch_expected_with_result,
)

name = "tapify"

rules = {
    "apply-assertions-order": apply_assertions_order,
    "apply-dedent": apply_dedent,
    "convert-deep-equal-to-equal": convert_deep_equal_to_equal,
    "convert-equal-to-deep-equal": convert_equal_to_deep_equal,
    "convert-equal-to-not-ok": convert_equal_to_not_ok,
    "convert-equal-to-ok": convert_equal_to_ok,
    "convert-no-error-to-not-ok": convert_no_error_to_not_ok,
    "convert-ok-to-not-ok": convert_ok_to_not_ok,
    "remove-default-messages": remove_default_messages,
    "remove-only": remove_only,
    "remove-skip": remove_skip,
    "remove-useless-condition": remove_useless_condition,
    "remove-useless-prefix": remove_useless_prefix,
    "remove-useless-t-end": remove_useless_t_end,
    "switch-expected-with-result": switch_expected_with_result,
}
