isA = createTypeChecker([
    ('-: node.args.length', '!=', 1),
    ('+: node.value', '=', 'a'),
])
