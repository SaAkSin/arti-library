import asyncio


async def main():
    pending = asyncio.sleep(0)
    try:
        asyncio.run(pending)
    finally:
        pending.close()


asyncio.run(main())
