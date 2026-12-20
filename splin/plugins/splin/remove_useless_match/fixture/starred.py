def match():
    return {
        **GUARDS,
        't.end()': lambda *_: True,
    }
