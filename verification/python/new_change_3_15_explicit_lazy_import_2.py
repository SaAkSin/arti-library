lazy import _library_unavailable_view

print("선언 완료")
try:
    print(_library_unavailable_view)
except ModuleNotFoundError:
    print("첫 사용에서 오류")
