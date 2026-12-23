import re

from splin.operator import set_literal_value
from splin.plugins.type_checker._dsl import text_of, traverse_dsl


def report(path):
    text = text_of(path)
    return f"Add missing spaces: '{text}' -> '{_change(text)}'"


def fix(path):
    set_literal_value(path, _change(text_of(path)))


def traverse(*, push):
    return traverse_dsl(_change, push)


def _change(text):
    if text[:1] not in ('+', '-'):
        return None
    spaced = re.sub(r'^([+-]):(?=\S)', r'\1: ', text)
    spaced = re.sub(r'(?<=\S)->', ' ->', spaced)
    return re.sub(r'->(?=\S)', '-> ', spaced)
