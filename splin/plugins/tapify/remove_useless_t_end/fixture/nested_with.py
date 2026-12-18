@test('clean: dry run removes nothing and reports what would be freed')
def _(t):
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        result = clean(_build(root, {'a': {'x': 10}}), dry=True)
        expected = (['x'], 10)
        t.deep_equal((_names(root, 'a'), result.freed), expected)
        t.end()
    t.end()
