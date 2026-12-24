is_foo = createTypeChecker([
    ('-: node.target -> !Name',),
    ('-: -> !', is_function),
    ('+: -> +',),
])


is_bar = createTypeChecker([
    ('+: node.elements.0 -> Name',),
    ('-: node.kind', '!=', 'const'),
    ('+: node -> Name',),
    ('+: scope ->', is_string),
    ('+: node.name ->', has_name),
])


is_baz = createTypeChecker([
    ('-: node.kind', '!=', 'a'),
    ('-: node.a -> +',),
    ('-', is_string),
    ('+: parent -> Call',),
])


is_neither = createTypeChecker([
    '-: node.a -> -',
    '-: node.b -> -',
    '+: -> +',
])


is_none = createTypeChecker([
    '-: node.skip -> +',
    '-: node.a -> +',
    '+: node.b -> -',
])


def is_compared(path):
    if not path.node.a > 1:
        return True

    return bool(path.node.b)
