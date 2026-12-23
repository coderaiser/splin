from splin.operator import set_literal_value
from splin.plugins.type_checker._dsl import text_of, traverse_dsl


def report(path):
    text = text_of(path)
    return f"Add missing colon: '{text}' -> '{_change(text)}'"


def fix(path):
    set_literal_value(path, _change(text_of(path)))


def traverse(*, push):
    return traverse_dsl(_change, push)


def _change(text):
    if len(text) > 1 and text[0] in '+-' and ':' not in text:
        return f'{text[0]}:{text[1:]}'
    return None
