PARAMS = ('Body', 'Cookie', 'File', 'Form', 'Header', 'Path', 'Query')


def is_param(name):
    head, _, last = name.rpartition('.')
    return head in ('fastapi', 'fastapi.params') and last in PARAMS
