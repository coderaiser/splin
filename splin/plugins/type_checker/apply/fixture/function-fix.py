# keeps the leading comment
is_one_import = createTypeChecker([
    ('-: parent -> !Import',),
    ('+: parent.node.names.length', '=', 1),
])
