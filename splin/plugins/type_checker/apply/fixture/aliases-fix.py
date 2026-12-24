is_aliased = createTypeChecker([
    '-: node.value -> -',
    '+: node.value -> Name',
])


is_path_alias = createTypeChecker([
    ('-: node.args.length', '>', 2),
    ('-: node.name.value', '!=', 'a'),
    ('-: node.value.star -> +',),
    ('+: node.body.0 -> Name',),
    ('+: node.body.1.func -> Call',),
    ('+: node.value -> Name',),
    ('+: node.name -> Call',),
])


is_guarded = createTypeChecker([
    '+: node.value.func -> +',
    '+: node.func.value -> Call',
])


is_listed = createTypeChecker([
    '-: node.elements.0.value -> -',
    '+: node.b -> +',
])


if debug:
    pass


is_copy = createTypeChecker([
    '-: node.body.a -> -',
    '+: node.body -> Name',
    '+: node.b -> +',
])
