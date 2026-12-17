def match():
    return {
        'a': lambda: True,
        'b': lambda variables: True,
    }


def replace():
    return {'a': lambda v: 'b'}
