import sys

def read_manifest(available):
    if not available:
        raise ValueError("목록 없음")
    return "읽기 완료"

for available in (1, 0):
    try:
        print(read_manifest(available))
    except ValueError:
        print("처리: %s" % sys.exc_info()[1])
