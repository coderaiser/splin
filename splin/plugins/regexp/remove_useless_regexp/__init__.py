from splin.plugins.regexp._pattern import fixer, plain_call, plain_replace


def report():
    return 'Use a string method instead of a regular expression'


def include():
    return ['Call']


def filter(path):
    return bool(_found(path))


def fix(path):
    variables, code = _found(path)
    fixer(path, variables, code)


def _found(path):
    search = plain_call(path, 'search')
    if search is not None:
        return search, '__a in __b'
    replaced = plain_replace(path)
    if replaced is not None:
        return replaced, '__c.replace(__a, __b)'
    return None
