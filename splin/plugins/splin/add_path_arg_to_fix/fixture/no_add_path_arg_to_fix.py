def fix(path):
    path.remove()


def other():
    path.remove()


def fix_other():
    path.remove()


def outer():
    def fix():
        path.remove()

    return fix


class A:
    def fix(self):
        path.remove()

    fix = lambda: path.remove()


fix_with_args = lambda: path.remove()
other = lambda: path.remove()
fix = 1
fix = lambda path: path.remove()
fix = lambda a, b: path.remove()
