def report():
    return "Use t.not_ok instead of t.no_error"


def replace():
    return {
        "t.no_error(__a)": "t.not_ok(__a)",
    }
