try:
    raise IndexError("범위")
except KeyError, IndexError:
    print("예외 처리")
