import asyncio


async def read_sensor(ready, began, available):
    print("측정 대기")
    began.set()
    await ready.wait()
    if not available:
        raise ValueError("측정값 없음")
    return 21


async def main():
    for available in (True, False):
        began = asyncio.Event()
        ready = asyncio.Event()

        reading = asyncio.ensure_future(read_sensor(ready, began, available))
        await began.wait()
        print("다른 일")
        ready.set()
        try:
            print("수신", await reading)
        except ValueError as error:
            print(error)


asyncio.run(main())
