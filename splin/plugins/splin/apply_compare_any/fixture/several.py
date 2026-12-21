def is_value(path):
    return compare(path, 'const __a = __b') or compare(path, 'let __a = __b') or compare(path, 'var __a = __b')
