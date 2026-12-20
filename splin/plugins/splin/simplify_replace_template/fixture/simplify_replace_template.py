def replace():
    return {
        't.end()': lambda variables, path: 'x()',
        't.ok(__a)': lambda *_: "y(__a)",
        't.equal(__a)': 'z()',
        't.pass()': transform,
    }
