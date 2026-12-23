from splin.operator import createTypeChecker

SIGNS = ('+', '-', '*')


def report():
    return 'Use an augmented assignment'


def match():
    return {f'__a = __a {sign} __b': _is_literal for sign in SIGNS}


def replace():
    return {f'__a = __a {sign} __b': f'__a {sign}= __b' for sign in SIGNS}


_is_literal = createTypeChecker(
    [
        '-: __a -> !Name',
        '+: __b -> Integer',
        '+: __b -> Float',
        '+: __b -> SimpleString',
    ]
)
