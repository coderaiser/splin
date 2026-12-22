from tapify import test

from splin import exit_codes


@test('exit_codes: the numbers are the numbers of putout')
def _(t):
    names = [name for name in vars(exit_codes) if name.isupper()]
    t.deep_equal([getattr(exit_codes, name) for name in names], list(range(16)))
    t.end()


@test('exit_codes: INVALID_OPTION is 7')
def _(t):
    result = exit_codes.INVALID_OPTION
    t.equal(result, 7)
    t.end()
