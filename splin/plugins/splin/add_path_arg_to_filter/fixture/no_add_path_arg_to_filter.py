def filter(path):
    return True


def other():
    return True


def filter_other():
    return True


def outer():
    def filter():
        return True

    return filter


class A:
    def filter(self):
        return True

    filter = lambda: True


filter_with_args = lambda a: True
other = lambda: True
filter = 1
filter = lambda path: True
filter = lambda a, b: True


def filter(*args):
    return True


def filter(**kwargs):
    return True


def filter(*, a):
    return True


filter = lambda *args: True
filter = lambda **kwargs: True
