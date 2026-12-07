from concurrent.futures import ThreadPoolExecutor


def convert(quantity):
    if quantity < 0:
        raise ValueError("수량 오류")
    return quantity * 2


with ThreadPoolExecutor(max_workers=2) as pool:
    first = pool.submit(convert, 21)
    second = pool.submit(convert, -1)
    print("반환", first.result())
    try:
        second.result()
    except ValueError as error:
        print("실패", error)
print("합류")
