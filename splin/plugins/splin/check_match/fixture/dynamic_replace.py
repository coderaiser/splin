def match():
    return {'a': check}


def replace():
    return dict.fromkeys(TEMPLATES, transform)
