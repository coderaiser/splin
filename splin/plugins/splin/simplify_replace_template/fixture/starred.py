def replace():
    return {
        **TEMPLATES,
        't.end()': lambda *_: 'x()',
    }
