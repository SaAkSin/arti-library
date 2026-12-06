import asyncio

async def open_resource():
    try:
        async with object():
            pass
    except (TypeError, AttributeError) as exc:
        print(type(exc).__name__)

asyncio.run(open_resource())
