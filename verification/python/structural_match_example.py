def describe(point):
    match point:
        case (x, y):
            return f"2차원 ({x}, {y})"
        case {"x": x, "y": y, "z": z}:
            return f"3차원 ({x}, {y}, {z})"
        case _:
            return "알 수 없는 모양"


print(describe((1, 2)))
print(describe([3, 4]))
print(describe({"x": 1, "y": 2, "z": 3, "w": 4}))
print(describe("ab"))
