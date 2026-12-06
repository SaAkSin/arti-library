import asyncio

async def values(amount):
    yield amount * 2

async def report():
    return [[item async for item in values(seed)] for seed in (3, 4)]

print(asyncio.run(report()))
