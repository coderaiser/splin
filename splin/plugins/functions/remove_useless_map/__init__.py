def report():
    return "Remove useless 'map()'"


def replace():
    return {
        'list(map(lambda __a: __a, __b))': 'list(__b)',
        'tuple(map(lambda __a: __a, __b))': 'tuple(__b)',
        'set(map(lambda __a: __a, __b))': 'set(__b)',
    }
