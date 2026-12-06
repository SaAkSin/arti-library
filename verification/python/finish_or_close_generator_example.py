def listing():
    try:
        yield "첫째"
        yield "둘째"
    finally:
        print("정리")


rows = listing()
print(next(rows))
print(rows.close())
print(next(rows, "종료"))
