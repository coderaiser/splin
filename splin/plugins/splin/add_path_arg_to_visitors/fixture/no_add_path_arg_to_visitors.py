def traverse(*, push):
    def unused():
        push(path)

    def visit(path):
        push(path)

    def not_referenced():
        return 1

    def attribute():
        return self.path

    return {
        'Call': visit,
        'Name': not_referenced,
        'Attribute': attribute,
        'Arg': lambda: 1,
        'Param': lambda path: path,
        'Dict': lambda node: path,
        'List': lambda: self.path,
        'Tuple': 1,
        'Set': lambda: [path for path in items],
    }


def traverse_other():
    return {'Call': lambda: path}


class A:
    def traverse(self):
        return {'Call': lambda: path}


def other():
    def traverse():
        return {'Call': lambda: path}

    return traverse


def traverse(a):
    return [dict.fromkeys(TYPES), dict.fromkeys(TYPES, 1)]
