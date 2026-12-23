from splin.operator import createTypeChecker

SIGNS = ('+', '-', '*')


def report():
    return 'Use an augmented assignment'


def match():
    return {f'__a = __a {sign} __b': isLiteral for sign in SIGNS}


def replace():
    return {f'__a = __a {sign} __b': f'__a {sign}= __b' for sign in SIGNS}


isLiteral = createTypeChecker(
    [
        '-: __a -> !Name',
        '+: __b -> Integer',
        '+: __b -> Float',
        '+: __b -> SimpleString',
    ]
)
