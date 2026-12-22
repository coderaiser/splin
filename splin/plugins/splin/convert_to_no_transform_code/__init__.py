def report():
    return "Use 'no_transform_code()' for the same code"


def replace():
    return {'t.transform_code(__a, __a)': 't.no_transform_code(__a)'}
