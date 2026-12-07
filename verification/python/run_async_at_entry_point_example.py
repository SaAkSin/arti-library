import asyncio


async def main():
    print("루프 진입")
    try:
        ready = asyncio.Event()
        asyncio.get_running_loop().call_soon(ready.set)
        await ready.wait()
        return 21
    finally:
        print("작업 정리")


if __name__ == "__main__":
    result = asyncio.run(main())
    print("반환", result)
