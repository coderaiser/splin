def report():
    return "Use 't.match()' instead of 't.ok()'"


def replace():
    return {
        't.ok(re.search(__a, __b))': 't.match(__b, __a)',
        't.ok(re.search(__a, __b), __c)': 't.match(__b, __a, __c)',
        't.ok(__a.search(__b))': 't.match(__b, __a)',
        't.ok(__a.search(__b), __c)': 't.match(__b, __a, __c)',
    }
