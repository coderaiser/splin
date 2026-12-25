def report():
    return "Avoid useless 'returns(None)'"


def replace():
    return {
        'stub().returns(None)': 'stub()',
    }
