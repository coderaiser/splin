def report():
    return "Use 't.called_with_no_args()' when arguments are absent"


def replace():
    return {
        't.called_with(__a)': 't.called_with_no_args(__a)',
        't.called_with(__a, [])': 't.called_with_no_args(__a)',
        't.called_with(__a, [], __b)': 't.called_with_no_args(__a, __b)',
    }
