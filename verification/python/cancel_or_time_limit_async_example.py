import asyncio


async def main():
    began = asyncio.Event()

    async def wait_for_reading():
        try:
            print("대기")
            began.set()
            await asyncio.Event().wait()
        finally:
            print("정리")

    reading = asyncio.create_task(wait_for_reading())
    await began.wait()
    print("취소 요청")
    reading.cancel()
    try:
        await reading
    except asyncio.CancelledError:
        print("취소 확인")


asyncio.run(main())
