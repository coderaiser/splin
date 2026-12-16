def report():
    return "Use t.not_ok when you compare with None, False or an empty string"


def replace():
    return {
        "t.equal(__a, None)": "t.not_ok(__a)",
        "t.equal(__a, False)": "t.not_ok(__a)",
        't.equal(__a, "")': "t.not_ok(__a)",
        "t.equal(__a, '')": "t.not_ok(__a)",
    }
