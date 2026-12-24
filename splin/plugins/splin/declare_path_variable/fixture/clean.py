def match():
    return {
        'a = __a': lambda variables, path: path.parent,
        'b': lambda variables: variables,
    }


key = lambda item: path
