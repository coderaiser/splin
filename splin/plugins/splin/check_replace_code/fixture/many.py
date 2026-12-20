def replace():
    return {
        'x = __a': 'y = __a',
        'x = ,': 'y = 1',
        'z = __a': 'z = __a, __c',
    }
