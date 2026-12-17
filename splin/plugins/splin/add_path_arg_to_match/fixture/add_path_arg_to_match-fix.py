def match():
    return {
        'a': lambda variables, path: True,
        'b': lambda variables, path: True,
    }


def replace():
    return {'a': lambda v, path: 'b'}
