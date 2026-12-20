def replace():
    return {
        't.end()': lambda variables, path: transform(variables),
        't.ok(__a)': lambda variables, path: f'x({variables})',
        't.pass()': lambda variables, path: variables['__a'],
        't.equal(__a)': 'z()',
    }


def match():
    return {'t.end()': lambda *_: 'x()'}
