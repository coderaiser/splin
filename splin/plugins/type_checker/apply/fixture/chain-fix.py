is_foo = createTypeChecker([
    ('+: parent -> Decorator',),
    ('-: parent -> !Call',),
    ('+: parent.node.func.value', '=', 'component'),
])
