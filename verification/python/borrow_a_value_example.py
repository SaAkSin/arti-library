from types import MappingProxyType


owner = {"count": 21}
view = MappingProxyType(owner)

print("조회:", view["count"])
try:
    view["count"] = 22
except TypeError:
    print("뷰로 쓰기 거부")

owner["count"] = 23
print("원본 변경 반영:", view["count"])
