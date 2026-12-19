def report():
    return 'Remove the comment'


def replace():
    return {'t.end()': 'x'}


def fix(path):
    path.remove()
