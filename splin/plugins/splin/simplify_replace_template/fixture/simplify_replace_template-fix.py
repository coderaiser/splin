def replace():
    return {
        't.end()': 'x()',
        't.ok(__a)': "y(__a)",
        't.equal(__a)': 'z()',
        't.pass()': transform,
    }
