def report():
    return 'Use t.not_ok when you check a negation'


def replace():
    return {
        't.ok(not __a)': 't.not_ok(__a)',
        't.ok(__a == None)': 't.not_ok(__a)',
    }
