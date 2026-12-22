import sys

from splin.operator.type_checker.instrument import get_coverage
from splin.operator.type_checker.report import report

__all__ = ['when_tests_ends']


def when_tests_ends(*, log=sys.stdout.write, coverage=None):
    code, message = report(get_coverage() if coverage is None else coverage)
    log(f'{message}\n')
    return code
