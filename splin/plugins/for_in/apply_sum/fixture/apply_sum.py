def f(xs):
    total = 0
    for x in xs:
        total += x.size

    count = 0
    for y in xs:
        if y:
            count += 1
    return total, count
