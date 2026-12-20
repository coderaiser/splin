def match():
    return {
        't.end()': lambda variables, path: True,
        't.ok(__a)': is_ok,
        't.equal(__a)': lambda *_: True,
    }
