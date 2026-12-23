import re

from splin.plugins.type_checker._dsl import set_text, text_of, traverse_dsl

MULTIPLE_SPACES_PATTERN = re.compile(' {2,}')


def report(path):
    text = text_of(path)
    return f"Remove useless spaces: '{text}' -> '{_change(text)}'"


def fix(path):
    set_text(path, _change(text_of(path)))


def traverse(*, push):
    return traverse_dsl(_change, push)


def _change(text):
    if text[:1] not in ('+', '-'):
        return None
    return MULTIPLE_SPACES_PATTERN.sub(' ', text).replace(' :', ':')
