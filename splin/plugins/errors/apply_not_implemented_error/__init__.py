def report():
    return "Raise 'NotImplementedError', not 'NotImplemented'"


def replace():
    return {
        'raise NotImplemented': 'raise NotImplementedError',
        'raise NotImplemented(__args)': 'raise NotImplementedError(__args)',
    }
