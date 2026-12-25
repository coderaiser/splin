def report():
    return 'Remove "test.skip"'


def replace():
    return {
        'test.skip.skip(__a)': 'test(__a)',
        'test.skip.skip(__a, __b)': 'test(__a, __b)',
        'test.skip(__a)': 'test(__a)',
        'test.skip(__a, __b)': 'test(__a, __b)',
    }
