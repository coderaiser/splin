import asyncio


async def load():
    pass


async def main():
    await load()
    await asyncio.sleep(1)


class A:
    async def save(self):
        pass

    async def run(self):
        await self.save()
