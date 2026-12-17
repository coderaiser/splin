def report():
    return 'Avoid \'test.only\''


def replace():
    return {
        'test.only(__a)': 'test(__a)',
        'test.only(__a, __b)': 'test(__a, __b)',
    }
