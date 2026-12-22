isA = createTypeChecker([
    '-: node.a -> -',
    '+: node.b -> +',
    ('+: node.c.length', '>', True),
])
