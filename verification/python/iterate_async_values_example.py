import asyncio


async def readings(next_ready):
    yield 21
    await next_ready.wait()
    yield 23


async def main():
    next_ready = asyncio.Event()
    async for value in readings(next_ready):
        print("수신", value)
        if value == 21:
            print("다음 값 준비")
            asyncio.get_running_loop().call_soon(next_ready.set)
    print("종료")


asyncio.run(main())
