def is_value(path):
    return compare(path, 'const __a = __b') and compare(path, 'let __a = __b')
