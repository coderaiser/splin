def is_sign(a):
    return a == '+'


is_foo = createTypeChecker([
    ('-: node.value -> !', is_sign),
    ('-: node.comma -> +',),
    ('-: node.elements.length', '>', 2),
    ('+: -> FunctionDef',),
    ('-: node.key ->', is_sign),
    ('+: node.name -> Name',),
])
