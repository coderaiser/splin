from splin.operator import set_literal_value
from splin.plugins.type_checker._dsl import text_of, traverse_dsl


def report(path):
    text = text_of(path)
    return f"Avoid trailing spaces: '{text}' -> '{_change(text)}'"


def fix(path):
    set_literal_value(path, _change(text_of(path)))


def traverse(*, push):
    return traverse_dsl(_change, push)


def _change(text):
    return text.rstrip() if text[:1] in ('+', '-') else None
