def report():
    return 'Avoid passing default messages to operators'


def replace():
    return {
        't.ok(__a, "should be truthy")': 't.ok(__a)',
        't.not_ok(__a, "should be falsy")': 't.not_ok(__a)',
        't.match(__a, __b, "should match")': 't.match(__a, __b)',
        't.not_match(__a, __b, "should not match")': 't.not_match(__a, __b)',
        't.equal(__a, __b, "should equal")': 't.equal(__a, __b)',
        't.not_equal(__a, __b, "should not equal")': 't.not_equal(__a, __b)',
        't.deep_equal(__a, __b, "should deep equal")': 't.deep_equal(__a, __b)',
        't.deep_equal(__a, __b, "should equal")': 't.deep_equal(__a, __b)',
        't.not_deep_equal(__a, __b, "should not deep equal")': 't.not_deep_equal(__a, __b)',
    }
