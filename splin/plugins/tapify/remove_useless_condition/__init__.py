def report():
    return 'Remove a useless condition'


def replace():
    return {
        't.ok(__a != None)': 't.ok(__a)',
        't.not_ok(__a == None)': 't.not_ok(__a)',
        't.ok(__a != False)': 't.ok(__a)',
        't.not_ok(__a == False)': 't.not_ok(__a)',
    }
