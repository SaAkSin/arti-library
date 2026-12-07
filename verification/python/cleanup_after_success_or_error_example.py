from io import StringIO

def read_batch(read_fails, cleanup_fails):
    handle = StringIO("읽기 완료")
    try:
        if read_fails:
            raise RuntimeError("읽기 실패")
        return handle.read()
    finally:
        handle.close()
        print("닫힘:", handle.closed)
        if cleanup_fails:
            raise RuntimeError("정리 실패")

for read_fails, cleanup_fails in ((False, False), (True, False), (True, True)):
    try:
        print(read_batch(read_fails, cleanup_fails))
    except RuntimeError as caught:
        print(caught, caught.__context__)
