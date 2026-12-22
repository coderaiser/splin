def f(xs):
    # squares
    result = []
    for x in xs:
        result.append(x * x)

    odd = []
    for y in xs:
        if y % 2:
            odd.append(y)

    return result, odd
