source = bytearray([21])

with memoryview(source) as view:
    print("범위 안:", view[0])

try:
    print(view[0])
except ValueError:
    print("뷰 사용 종료")
print("원본:", source[0])
