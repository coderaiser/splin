is_droppable = createTypeChecker([
    '+: value -> Float',
    '+: value -> Integer',
])


is_target = createTypeChecker([
    '+: func -> Name',
    '+: func -> Attribute',
])


is_call = createTypeChecker([
    '+: -> Call',
    '+: value -> Name',
])


is_not_target = createTypeChecker([
    '-: -> Name',
    '-: -> Call',
    '+: -> +',
])


is_name = createTypeChecker([
    '+: -> Name',
])


def is_other(a):
    if type_of(a) != 'Name':
        return False

    if type_of(a) not in ('Call', 'List'):
        return False

    return isCall(a)


check = createTypeChecker([
    '+: -> Call',
])
