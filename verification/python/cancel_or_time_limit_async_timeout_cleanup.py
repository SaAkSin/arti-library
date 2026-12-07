import asyncio


async def main():
    try:
        async with asyncio.timeout(0):
            try:
                print("대기")
                await asyncio.Event().wait()
            finally:
                print("정리")
    except TimeoutError:
        print("시간 제한 확인")


asyncio.run(main())
