async def f(a):
    result = []
    async for x in a:
        result.append(x)
    return result


def g(a):
    result = []
    for x, y in a:
        result.append(x)
    return result
