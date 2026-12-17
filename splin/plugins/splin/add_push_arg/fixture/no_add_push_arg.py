def traverse(*, push):
    return {'Call': push}


def traverse_other():
    return {'Call': push}


class A:
    def traverse(self):
        return push


def unused():
    return 1
