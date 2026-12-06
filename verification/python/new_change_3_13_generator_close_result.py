def stream():
    try:
        yield "기록 중"
    except GeneratorExit:
        return "기록 종료"


active = stream()
next(active)
print(active.close())
