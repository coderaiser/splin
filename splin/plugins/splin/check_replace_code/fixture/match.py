def match():
    return {'x = __a': lambda variables, path: True}


def replace():
    return {
        'x = ,': 'y = __b',
    }
