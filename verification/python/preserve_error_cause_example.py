original = ValueError("장치 기록 없음")

def load_batch():
    try:
        raise original
    except ValueError as source:
        raise RuntimeError("묶음 읽기 실패") from source

try:
    load_batch()
except RuntimeError as wrapped:
    print(wrapped)
    print(wrapped.__cause__)
    print(wrapped.__cause__ is original)
