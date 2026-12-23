from splin.operator import createTypeChecker


def report():
    return "Use 't.transform_with_options()' instead of 't.transform()'"


def match():
    return {'t.transform(__a, __b)': hasLiteralOption}


def replace():
    return {
        't.transform(__a, __b)': 't.transform_with_options(__a, __b)',
        't.transform_with_options(__a)': 't.transform(__a)',
    }


isLiteral = createTypeChecker(
    [
        '+: -> Integer',
        '+: -> Float',
        '+: -> SimpleString',
    ]
)


hasLiteralOption = createTypeChecker(
    [
        ('-: __b.value -> !Dict',),
        ('-: __b.value.elements -> -',),
        ('+: __b.value.elements.0.value', isLiteral),
    ]
)
