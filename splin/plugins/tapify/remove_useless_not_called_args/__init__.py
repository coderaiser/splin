def report():
    return "Remove useless 'not_called' args"


def replace():
    return {
        't.not_called(__a, [])': 't.not_called(__a)',
        't.not_called(__a, [__b])': 't.not_called(__a)',
    }
