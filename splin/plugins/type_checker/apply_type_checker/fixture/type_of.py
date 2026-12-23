def _is_droppable(arg):
    return type_of(arg.value) in ('Float', 'Integer', 'Name', 'SimpleString')
