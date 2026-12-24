from splin.plugins.regexp import remove_duplicates_from_character_class as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('regexp/duplicates-in-class: report: remove_duplicates_from_character_class')
def _(t):
    t.report(
        'remove_duplicates_from_character_class',
        [
            'Remove duplicates from a character class',
            'Remove duplicates from a character class',
        ],
    )
    t.end()


@test('regexp/duplicates-in-class: transform: remove_duplicates_from_character_class')
def _(t):
    t.transform('remove_duplicates_from_character_class')
    t.end()


@test('regexp/duplicates-in-class: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('regexp/duplicates-in-class: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
