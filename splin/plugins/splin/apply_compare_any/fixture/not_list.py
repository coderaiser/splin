def is_value(path):
    return compare_any(path, templates) or compare(path, 'let __a = __b')
