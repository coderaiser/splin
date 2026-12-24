is_a = createTypeChecker([
    ('-: -> !Name',),
    ('+: value', '=', 'a'),
])


is_not_b = createTypeChecker([
    ('-: node.func -> !Name',),
    ('-: node.func.value', '!=', 'b'),
    ('+: -> +',),
])


is_this = createTypeChecker([
    ('-: -> !Name',),
    ('+: node.value', '=', 'this'),
])


is_parent_name = createTypeChecker([
    ('-: parent -> !Name',),
    ('+: parent.node.value', '=', 'a'),
])


is_child = createTypeChecker([
    ('-: node.value -> !Name',),
    ('+: node.value.value', '=', 'c'),
])


is_option_or_call = createTypeChecker([
    ('+: node -> Call',),
    ('-: node.value -> !Integer',),
    ('+: node.value.value', '=', '1'),
])
