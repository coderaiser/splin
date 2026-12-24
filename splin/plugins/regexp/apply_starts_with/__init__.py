from splin.plugins.regexp._pattern import fixer, plain_call


def report():
    return "Use 'str.startswith()' instead of 're.match()'"


def include():
    return ['Call']


def filter(path):
    return plain_call(path, 'match', prefix='^') is not None


def fix(path):
    fixer(path, plain_call(path, 'match', prefix='^'), '__b.startswith(__a)')
