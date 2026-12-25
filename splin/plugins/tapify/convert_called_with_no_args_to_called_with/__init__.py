def report():
    return "Use 't.called_with()' when arguments are present"


def replace():
    return {
        't.called_with_no_args(__a, [__b])': 't.called_with(__a, [__b])',
        't.called_with_no_args(__a, [__b], __c)': 't.called_with(__a, [__b], __c)',
    }
