from splin import template
from splin.operator import compare, replace_with
from splin.plugins.splin._test_title import test_title

KINDS = (
    'report',
    'report with options',
    'no report',
    'no report with options',
    'transform',
    'transform with options',
    'no transform',
    'no transform with options',
    'no report after transform',
)
CALLS = {
    't.report(__a, __b)': ('report', 'report'),
    't.report_with_options(__a, __b, __c)': ('report_with_options', 'report with options'),
    't.no_report(__a)': ('no_report', 'no report'),
    't.no_report(__a, __b)': ('no_report', 'no report'),
    't.no_report_after_transform(__a)': (
        'no_report_after_transform',
        'no report after transform',
    ),
    't.no_report_with_options(__a, __b)': ('no_report_with_options', 'no report with options'),
    't.transform(__a)': ('transform', 'transform'),
    't.transform(__a, __b)': ('transform', 'transform'),
    't.transform_with_options(__a, __b)': ('transform_with_options', 'transform with options'),
    't.no_transform(__a)': ('no_transform', 'no transform'),
    't.no_transform_with_options(__a, __b)': (
        'no_transform_with_options',
        'no transform with options',
    ),
}


def report(path):
    name, kind = next(value for code, value in CALLS.items() if compare(path.node, code))
    return f"Use ': {kind}' in test message when using 't.{name}()'"


def match():
    return {code: _is_wrong(kind) for code, (_, kind) in CALLS.items()}


def replace():
    return {code: _fix(kind) for code, (_, kind) in CALLS.items()}


def _is_wrong(kind):
    def check(_variables, path):
        title = test_title(path)
        if title is None:
            return False
        segments = title.node.evaluated_value.split(': ')
        return kind not in segments and any(segment in KINDS for segment in segments)

    return check


def _fix(kind):
    def transform(_variables, path):
        title = test_title(path)
        segments = title.node.evaluated_value.split(': ')
        index = next(i for i, segment in enumerate(segments) if segment in KINDS)
        segments[index] = kind
        replace_with(title, template(repr(': '.join(segments))))

    return transform
