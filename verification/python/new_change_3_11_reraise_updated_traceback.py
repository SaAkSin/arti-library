def read():
    raise ValueError("빈 자료")

try:
    try:
        read()
    except ValueError as active:
        active.__traceback__ = None
        raise
except ValueError as reraised:
    print("지워짐" if reraised.__traceback__ is None else "기존 기록")
