def scan():
    try:
        yield "대기"
    except ValueError:
        yield "입력 오류"

stream = scan()
next(stream)
print(stream.throw(ValueError, "자료", None))
