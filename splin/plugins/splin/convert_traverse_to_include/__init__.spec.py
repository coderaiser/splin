from splin.plugins.splin import convert_traverse_to_include as rule
from splin.test import create_test

test = create_test(__file__, rule)

MESSAGE = "Use 'include' instead of 'traverse'"


@test('splin/convert-traverse-to-include: report: convert_traverse_to_include')
def _(t):
    t.report('convert_traverse_to_include', MESSAGE)
    t.end()


@test('splin/convert-traverse-to-include: transform: convert_traverse_to_include')
def _(t):
    t.transform('convert_traverse_to_include')
    t.end()


@test('splin/convert-traverse-to-include: no report: no_push')
def _(t):
    t.no_report('no_push')
    t.end()


@test('splin/convert-traverse-to-include: no transform: no_push')
def _(t):
    t.no_transform('no_push')
    t.end()


@test('splin/convert-traverse-to-include: no report: no_lambda')
def _(t):
    t.no_report('no_lambda')
    t.end()


@test('splin/convert-traverse-to-include: no transform: no_lambda')
def _(t):
    t.no_transform('no_lambda')
    t.end()


@test('splin/convert-traverse-to-include: no report: with_options')
def _(t):
    t.no_report('with_options')
    t.end()


@test('splin/convert-traverse-to-include: no transform: with_options')
def _(t):
    t.no_transform('with_options')
    t.end()


@test('splin/convert-traverse-to-include: no report: no_keyword_only')
def _(t):
    t.no_report('no_keyword_only')
    t.end()


@test('splin/convert-traverse-to-include: no transform: no_keyword_only')
def _(t):
    t.no_transform('no_keyword_only')
    t.end()


@test('splin/convert-traverse-to-include: no report: not_string_key')
def _(t):
    t.no_report('not_string_key')
    t.end()


@test('splin/convert-traverse-to-include: no transform: not_string_key')
def _(t):
    t.no_transform('not_string_key')
    t.end()


@test('splin/convert-traverse-to-include: no report: no_dict')
def _(t):
    t.no_report('no_dict')
    t.end()


@test('splin/convert-traverse-to-include: no transform: no_dict')
def _(t):
    t.no_transform('no_dict')
    t.end()


@test('splin/convert-traverse-to-include: no report: extra_statement')
def _(t):
    t.no_report('extra_statement')
    t.end()


@test('splin/convert-traverse-to-include: no transform: extra_statement')
def _(t):
    t.no_transform('extra_statement')
    t.end()


@test('splin/convert-traverse-to-include: no report: not_traverse')
def _(t):
    t.no_report('not_traverse')
    t.end()


@test('splin/convert-traverse-to-include: no transform: not_traverse')
def _(t):
    t.no_transform('not_traverse')
    t.end()


@test('splin/convert-traverse-to-include: no report: nested')
def _(t):
    t.no_report('nested')
    t.end()


@test('splin/convert-traverse-to-include: no transform: nested')
def _(t):
    t.no_transform('nested')
    t.end()


@test('splin/convert-traverse-to-include: no report: empty')
def _(t):
    t.no_report('empty')
    t.end()


@test('splin/convert-traverse-to-include: no transform: empty')
def _(t):
    t.no_transform('empty')
    t.end()


@test('splin/convert-traverse-to-include: report: filter')
def _(t):
    t.report('filter', MESSAGE)
    t.end()


@test('splin/convert-traverse-to-include: transform: filter')
def _(t):
    t.transform('filter')
    t.end()


@test('splin/convert-traverse-to-include: report: nested_function')
def _(t):
    t.report('nested_function', MESSAGE)
    t.end()


@test('splin/convert-traverse-to-include: transform: nested_function')
def _(t):
    t.transform('nested_function')
    t.end()


@test('splin/convert-traverse-to-include: report: nested_return')
def _(t):
    t.report('nested_return', MESSAGE)
    t.end()


@test('splin/convert-traverse-to-include: transform: nested_return')
def _(t):
    t.transform('nested_return')
    t.end()


@test('splin/convert-traverse-to-include: no report: no_last_push')
def _(t):
    t.no_report('no_last_push')
    t.end()


@test('splin/convert-traverse-to-include: no transform: no_last_push')
def _(t):
    t.no_transform('no_last_push')
    t.end()


@test('splin/convert-traverse-to-include: no report: one_statement')
def _(t):
    t.no_report('one_statement')
    t.end()


@test('splin/convert-traverse-to-include: no transform: one_statement')
def _(t):
    t.no_transform('one_statement')
    t.end()


@test('splin/convert-traverse-to-include: no report: return_value')
def _(t):
    t.no_report('return_value')
    t.end()


@test('splin/convert-traverse-to-include: no transform: return_value')
def _(t):
    t.no_transform('return_value')
    t.end()


@test('splin/convert-traverse-to-include: no report: push_twice')
def _(t):
    t.no_report('push_twice')
    t.end()


@test('splin/convert-traverse-to-include: no transform: push_twice')
def _(t):
    t.no_transform('push_twice')
    t.end()


@test('splin/convert-traverse-to-include: no report: filter_couple')
def _(t):
    t.no_report('filter_couple')
    t.end()


@test('splin/convert-traverse-to-include: no transform: filter_couple')
def _(t):
    t.no_transform('filter_couple')
    t.end()


@test('splin/convert-traverse-to-include: no report: other_visitor')
def _(t):
    t.no_report('other_visitor')
    t.end()


@test('splin/convert-traverse-to-include: no transform: other_visitor')
def _(t):
    t.no_transform('other_visitor')
    t.end()


@test('splin/convert-traverse-to-include: no report: two_params')
def _(t):
    t.no_report('two_params')
    t.end()


@test('splin/convert-traverse-to-include: no transform: two_params')
def _(t):
    t.no_transform('two_params')
    t.end()


@test('splin/convert-traverse-to-include: no report: not_function')
def _(t):
    t.no_report('not_function')
    t.end()


@test('splin/convert-traverse-to-include: no transform: not_function')
def _(t):
    t.no_transform('not_function')
    t.end()


@test('splin/convert-traverse-to-include: no report: push_other_arg')
def _(t):
    t.no_report('push_other_arg')
    t.end()


@test('splin/convert-traverse-to-include: no transform: push_other_arg')
def _(t):
    t.no_transform('push_other_arg')
    t.end()


@test('splin/convert-traverse-to-include: no report: no_return_after')
def _(t):
    t.no_report('no_return_after')
    t.end()


@test('splin/convert-traverse-to-include: no transform: no_return_after')
def _(t):
    t.no_transform('no_return_after')
    t.end()


@test('splin/convert-traverse-to-include: no report: last_compound')
def _(t):
    t.no_report('last_compound')
    t.end()


@test('splin/convert-traverse-to-include: no transform: last_compound')
def _(t):
    t.no_transform('last_compound')
    t.end()


@test('splin/convert-traverse-to-include: no report: same_line')
def _(t):
    t.no_report('same_line')
    t.end()


@test('splin/convert-traverse-to-include: no transform: same_line')
def _(t):
    t.no_transform('same_line')
    t.end()


@test('splin: convert-traverse-to-include: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()


@test('splin: convert-traverse-to-include: no transform: last_call_routes')
def _(t):
    t.no_transform('last_call_routes')
    t.end()


@test('splin: convert-traverse-to-include: no transform: branch_routes')
def _(t):
    t.no_transform('branch_routes')
    t.end()
