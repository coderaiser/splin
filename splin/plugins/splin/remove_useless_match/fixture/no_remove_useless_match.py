def match():
    return {
        't.end()': lambda variables, path: False,
        't.ok(__a)': is_ok,
        't.equal(__a)': lambda variables, _: is_primitive(variables['__a']),
        't.pass()': lambda *_: not True,
    }


def other():
    return {'t.end()': lambda *_: True}
