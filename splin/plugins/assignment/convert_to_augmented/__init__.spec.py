from splin.plugins.assignment import convert_to_augmented as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('assignment/convert-to-augmented: report: convert_to_augmented')
def _(t):
    t.report(
        'convert_to_augmented',
        [
            'Use an augmented assignment',
            'Use an augmented assignment',
            'Use an augmented assignment',
            'Use an augmented assignment',
            'Use an augmented assignment',
        ],
    )
    t.end()


@test('assignment/convert-to-augmented: transform: convert_to_augmented')
def _(t):
    t.transform('convert_to_augmented')
    t.end()


@test('assignment/convert-to-augmented: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('assignment/convert-to-augmented: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
