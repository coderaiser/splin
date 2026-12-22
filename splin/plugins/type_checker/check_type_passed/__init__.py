from splin.operator import is_type_exists
from splin.plugins.type_checker._dsl import checker_rules, is_tuple_of, text_of, traverse_checkers


def report(path):
    return f"Unknown type detected: '{_type_name(text_of(path))}'"


def traverse(*, push):
    def visit(_path, array):
        for found in checker_rules(array):
            rule = found.get('elements.0.value') if is_tuple_of(found, 1) else found
            name = _type_name(text_of(rule))
            if name and not is_type_exists(name):
                push(rule)

    return traverse_checkers(visit)


def _type_name(text):
    if not text:
        return None
    if ' -> ' not in text:
        return text if text.isidentifier() else None
    name = text.rpartition(' ')[2].removeprefix('!')
    return name if name.isidentifier() else None
