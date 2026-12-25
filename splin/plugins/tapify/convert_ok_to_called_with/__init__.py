def report():
    return "Use a stub operator instead of 't.ok()'"


def replace():
    return {
        't.ok(__a.called_with())': 't.called_with_no_args(__a)',
        't.ok(__a.called_with(), __b)': 't.called_with_no_args(__a, __b)',
        't.ok(__a.called_with(__b))': 't.called_with(__a, [__b])',
        't.ok(__a.called_with(__b), __c)': 't.called_with(__a, [__b], __c)',
        't.ok(__a.called_with(__b, __c))': 't.called_with(__a, [__b, __c])',
        't.not_ok(__a.called)': 't.not_called(__a)',
        't.not_ok(__a.called, __b)': 't.not_called(__a, __b)',
    }
