from splin.plugins.splin import (
    convert_match_to_function,
    convert_replace_to_function,
    convert_report_to_function,
    includer,
    remove_comments,
    shorten_path_get,
)

name = 'splin'

rules = {
    'convert-match-to-function': convert_match_to_function,
    'convert-replace-to-function': convert_replace_to_function,
    'convert-report-to-function': convert_report_to_function,
    'includer': includer,
    'remove-comments': remove_comments,
    'shorten-path-get': shorten_path_get,
}
