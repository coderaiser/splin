def is_value(path):
    return compare_any(path, ['const __a = __b']) or compare(path, 'let __a = __b')
