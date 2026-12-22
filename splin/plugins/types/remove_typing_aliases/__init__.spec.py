from splin.plugins.types import remove_typing_aliases as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('types/remove-typing-aliases: report: remove_typing_aliases')
def _(t):
    t.report(
        'remove_typing_aliases',
        [
            "Use modern types instead of aliases of 'typing': List, Dict, Callable",
            "Use modern types instead of aliases of 'typing': Set",
        ],
    )
    t.end()


@test('types/remove-typing-aliases: transform: remove_typing_aliases')
def _(t):
    t.transform('remove_typing_aliases')
    t.end()


@test('types/remove-typing-aliases: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('types/remove-typing-aliases: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('types/remove-typing-aliases: transform: moved')
def _(t):
    t.transform('moved')
    t.end()


@test('types/remove-typing-aliases: transform: mixed')
def _(t):
    t.transform('mixed')
    t.end()
