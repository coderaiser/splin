def is_value(path):
    return compare_any(path, []) or compare(path, 'let __a = __b')
