from splin.plugins.type_checker import declare as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: declare: transform')
def _(t):
    t.transform_code(
        'createTypeChecker([])\n',
        'from splin.operator import createTypeChecker\ncreateTypeChecker([])\n',
    )
    t.end()
