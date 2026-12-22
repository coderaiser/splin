def f(xs):
    # squares
    result = [x * x for x in xs]

    odd = [y for y in xs if y % 2]

    return result, odd
