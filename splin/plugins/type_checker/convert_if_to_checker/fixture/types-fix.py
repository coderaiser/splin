isA = createTypeChecker([
    '-: node -> !Name',
    '+: parent -> Call',
    '+: node.func -> Name',
])
