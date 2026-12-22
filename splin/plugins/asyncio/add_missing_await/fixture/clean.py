async def load():
    pass


def sync():
    load()


@wrap
async def wrapped():
    pass


async def stream():
    yield 1


async def main():
    await load()
    task = load()
    wrapped()
    stream()
    other()
    self.load()
    f = lambda: load()


async def shadow(load):
    load()


class A:
    async def run(self):
        self.missing()
        load.x()


load()


async def chained():
    a.b.c()
    d[0]()
