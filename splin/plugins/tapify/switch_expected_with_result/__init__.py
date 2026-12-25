def report():
    return '"result" should be before "expected"'


def replace():
    return {
        't.equal(expected, __a)': 't.equal(__a, expected)',
        't.equal(expected, __a, __b)': 't.equal(__a, expected, __b)',
        't.deep_equal(expected, __a)': 't.deep_equal(__a, expected)',
        't.deep_equal(expected, __a, __b)': 't.deep_equal(__a, expected, __b)',
    }
