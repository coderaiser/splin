def report():
    return "Avoid useless empty dict passed to 't.transform()'"


def replace():
    return {'t.transform(__a, {})': 't.transform(__a)'}
