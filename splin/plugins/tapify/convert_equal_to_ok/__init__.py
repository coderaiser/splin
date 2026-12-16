def report():
    return "Use t.ok when you compare with True"


def replace():
    return {
        "t.equal(__a, True)": "t.ok(__a)",
    }
