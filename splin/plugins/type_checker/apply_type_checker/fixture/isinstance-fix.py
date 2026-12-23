is_target = createTypeChecker([
    '+: func -> Name',
    '+: func -> Attribute',
])


is_call = createTypeChecker([
    '+: -> Call',
    '+: value -> Name',
])
