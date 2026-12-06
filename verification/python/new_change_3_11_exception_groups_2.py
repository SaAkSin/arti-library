try:
    try:
        raise ExceptionGroup("수집", [ValueError("입력")])
    except* ValueError:
        raise RuntimeError("대체")
except RuntimeError:
    print("대체 예외")
