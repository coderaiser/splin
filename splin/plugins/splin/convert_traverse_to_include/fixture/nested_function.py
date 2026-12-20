import os


def traverse(*, push):
    def visit(path):
        def check():
            return True

        if not check():
            return
        push(path)

    return {'Name': visit}
