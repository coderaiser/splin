from splin.plugins.type_checker._dsl import set_text, text_of, traverse_dsl


def report(path):
    text = text_of(path)
    return f"Remove useless colon: '{text}' -> '{_change(text)}'"


def fix(path):
    set_text(path, _change(text_of(path)))


def traverse(*, push):
    return traverse_dsl(_change, push)


def _change(text):
    return text[0] if text in ('+:', '-:') else None
