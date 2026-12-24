from splin.plugins.regexp._pattern import fixer, plain_call


def report():
    return "Use 'str.endswith()' instead of 're.search()'"


def include():
    return ['Call']


def filter(path):
    return plain_call(path, 'search', suffix='\\Z') is not None


def fix(path):
    fixer(path, plain_call(path, 'search', suffix='\\Z'), '__b.endswith(__a)')
