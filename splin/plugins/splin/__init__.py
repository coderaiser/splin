from splin.plugins.splin import (
    add_path_arg_to_filter,
    add_path_arg_to_fix,
    add_path_arg_to_match,
    add_path_arg_to_visitors,
    add_push_arg,
    add_traverse_args,
    apply_fixture_name_to_message,
    apply_remove,
    check_match,
    convert_match_to_function,
    convert_replace_to_function,
    convert_replace_to_traverse,
    convert_report_to_function,
    declare,
    includer,
    shorten_path_get,
)

name = 'splin'

rules = {
    'add-path-arg-to-filter': add_path_arg_to_filter,
    'add-path-arg-to-fix': add_path_arg_to_fix,
    'add-path-arg-to-match': add_path_arg_to_match,
    'add-path-arg-to-visitors': add_path_arg_to_visitors,
    'add-push-arg': add_push_arg,
    'add-traverse-args': add_traverse_args,
    'apply-fixture-name-to-message': apply_fixture_name_to_message,
    'apply-remove': apply_remove,
    'check-match': check_match,
    'convert-match-to-function': convert_match_to_function,
    'convert-replace-to-function': convert_replace_to_function,
    'convert-replace-to-traverse': convert_replace_to_traverse,
    'convert-report-to-function': convert_report_to_function,
    'declare': declare,
    'includer': includer,
    'shorten-path-get': shorten_path_get,
}
