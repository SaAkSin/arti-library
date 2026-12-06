try:
    raise ExceptionGroup("보류", [IndexError("범위")])
except* KeyError, IndexError:
    print("묶음 처리")
