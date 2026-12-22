from splin.operator import is_type_exists
from splin.plugins.type_checker._dsl import set_text, text_of, traverse_dsl


def report(path):
    text = text_of(path)
    return f"Add missing arrow: '{text}' -> '{_change(text)}'"


def fix(path):
    set_text(path, _change(text_of(path)))


def traverse(*, push):
    return traverse_dsl(_change, push)


def _change(text):
    sign, separator, rest = text.partition(': ')
    if not separator or sign not in ('+', '-') or '->' in rest:
        return None
    if rest.startswith('!') or is_type_exists(rest):
        return f'{sign}: -> {rest}'
    return None
