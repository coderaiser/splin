async def f(a):
    result = 0
    async for x in a:
        result += x
    return result


def g(a):
    result = 0
    for x, y in a:
        result += x
    return result
