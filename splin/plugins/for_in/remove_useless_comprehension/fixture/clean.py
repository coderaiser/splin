a = [x.y for x in xs]
b = [x for x in xs if x]
c = [y for x in xs for y in x]
d = [x for x, y in xs]
e = {x: x for x in xs}


async def f():
    return [x async for x in xs]


def g(list):
    return [x for x in list]
