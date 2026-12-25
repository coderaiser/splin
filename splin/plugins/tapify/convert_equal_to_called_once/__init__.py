def report():
    return "Use 't.called_once()' instead of 't.equal()'"


def replace():
    return {
        't.equal(__a.call_count, 1)': 't.called_once(__a)',
        't.equal(__a.call_count, 1, __b)': 't.called_once(__a, __b)',
    }
