def is_value(path):
    return compare_any(path, ['const __a = __b', 'let __a = __b', 'var __a = __b'])
