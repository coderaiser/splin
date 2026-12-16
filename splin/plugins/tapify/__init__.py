from splin.plugins.tapify import (
    add_t_end,
    apply_assertions_order,
    convert_deep_equal_to_equal,
    convert_equal_to_deep_equal,
    convert_equal_to_not_ok,
    convert_equal_to_ok,
    convert_no_error_to_not_ok,
    convert_ok_to_not_ok,
    extract_result_from_assertion,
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
    "add-t-end": add_t_end,
    "apply-assertions-order": apply_assertions_order,
    "convert-deep-equal-to-equal": convert_deep_equal_to_equal,
    "convert-equal-to-deep-equal": convert_equal_to_deep_equal,
    "convert-equal-to-not-ok": convert_equal_to_not_ok,
    "convert-equal-to-ok": convert_equal_to_ok,
    "convert-no-error-to-not-ok": convert_no_error_to_not_ok,
    "convert-ok-to-not-ok": convert_ok_to_not_ok,
    "extract-result-from-assertion": extract_result_from_assertion,
    "remove-default-messages": remove_default_messages,
    "remove-only": remove_only,
    "remove-skip": remove_skip,
    "remove-useless-condition": remove_useless_condition,
    "remove-useless-prefix": remove_useless_prefix,
    "remove-useless-t-end": remove_useless_t_end,
    "switch-expected-with-result": switch_expected_with_result,
}
