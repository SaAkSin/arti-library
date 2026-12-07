import asyncio


async def main():
    async def value(name):
        return name

    async with asyncio.TaskGroup() as tasks:
        north = tasks.create_task(value("북쪽"))
        south = tasks.create_task(value("남쪽"))
    print(north.result(), south.result())

    started = asyncio.Event()

    async def waiting():
        try:
            print("북쪽 대기")
            started.set()
            await asyncio.Event().wait()
        finally:
            print("북쪽 정리")

    async def fail():
        await started.wait()
        print("남쪽 실패")
        raise ValueError("측정값 없음")

    try:
        async with asyncio.TaskGroup() as tasks:
            tasks.create_task(waiting())
            tasks.create_task(fail())
    except* ValueError:
        print("그룹 실패 확인")


asyncio.run(main())
