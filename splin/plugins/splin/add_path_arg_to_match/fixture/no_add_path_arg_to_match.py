def match():
    return {
        'a': lambda variables, path: True,
        'b': check,
        'c': 1,
    }


def replace():
    return dict.fromkeys(TEMPLATES, transform)


def other():
    return {'a': lambda: 1}


class A:
    def match(self):
        return {'a': lambda: 1}


def match_(a):
    return dict.fromkeys(TEMPLATES, lambda: 1)
