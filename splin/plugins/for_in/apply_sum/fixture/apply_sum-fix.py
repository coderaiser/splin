def f(xs):
    total = sum(x.size for x in xs)

    count = sum(1 for y in xs if y)
    return total, count
