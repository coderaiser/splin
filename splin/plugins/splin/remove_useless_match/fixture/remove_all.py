def match():
    return {
        't.end()': lambda variables, path: True,
        't.equal(__a)': lambda *_: True,
    }


def replace():
    return {'t.end()': 'x'}
