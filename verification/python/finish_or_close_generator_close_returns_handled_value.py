def listing():
    try:
        yield "첫째"
    except GeneratorExit:
        return "정리 확인"
    finally:
        print("정리")


rows = listing()
print(next(rows))
print(rows.close())
